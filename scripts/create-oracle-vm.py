#!/usr/bin/env python3
"""
IsraCraft - Oracle Cloud VM Automation
Creates a free-tier ARM VM and deploys the Minecraft server automatically.
"""
import oci, time, sys

# Config (from ~/.oci/config)
config = oci.config.from_file()
TENANCY_ID = config["tenancy"]
REGION = config["region"]

print(f"Connected to Oracle Cloud | Region: {REGION}")
print(f"Tenancy: {TENANCY_ID[:40]}...")

# Clients
identity = oci.identity.IdentityClient(config)
compute   = oci.core.ComputeClient(config)
network   = oci.core.VirtualNetworkClient(config)

# ── Step 1: Get root compartment + availability domain ──
compartment_id = TENANCY_ID
ads = identity.list_availability_domains(compartment_id).data
ad_name = ads[0].name
print(f"Availability Domain: {ad_name}")

# ── Step 2: Find Ubuntu 22.04 ARM image ──
print("Finding Ubuntu 22.04 ARM image...")
images = compute.list_images(
    compartment_id,
    operating_system="Canonical Ubuntu",
    operating_system_version="22.04",
    shape="VM.Standard.A1.Flex",
    sort_by="TIMECREATED",
    sort_order="DESC"
).data
if not images:
    print("ERROR: No Ubuntu 22.04 ARM image found in this region.")
    sys.exit(1)
image_id = images[0].id
print(f"Image: {images[0].display_name}")

# ── Step 3: Create VCN ──
print("Creating VCN (Virtual Cloud Network)...")
vcn = network.create_vcn(oci.core.models.CreateVcnDetails(
    compartment_id=compartment_id,
    display_name="isracraft-vcn",
    cidr_block="10.0.0.0/16",
    dns_label="isracraft"
)).data
vcn_id = vcn.id
oci.wait_until(network, network.get_vcn(vcn_id), "lifecycle_state", "AVAILABLE")
print(f"VCN created: {vcn_id[:40]}...")

# ── Step 4: Internet Gateway ──
igw = network.create_internet_gateway(oci.core.models.CreateInternetGatewayDetails(
    compartment_id=compartment_id,
    vcn_id=vcn_id,
    display_name="isracraft-igw",
    is_enabled=True
)).data
igw_id = igw.id

# ── Step 5: Route Table ──
rt = network.create_route_table(oci.core.models.CreateRouteTableDetails(
    compartment_id=compartment_id,
    vcn_id=vcn_id,
    display_name="isracraft-rt",
    route_rules=[oci.core.models.RouteRule(
        destination="0.0.0.0/0",
        network_entity_id=igw_id
    )]
)).data
rt_id = rt.id

# ── Step 6: Security List (open ports 22, 25565, 8123) ──
sl = network.create_security_list(oci.core.models.CreateSecurityListDetails(
    compartment_id=compartment_id,
    vcn_id=vcn_id,
    display_name="isracraft-sl",
    ingress_security_rules=[
        oci.core.models.IngressSecurityRule(
            protocol="6", source="0.0.0.0/0",
            tcp_options=oci.core.models.TcpOptions(
                destination_port_range=oci.core.models.PortRange(min=22, max=22))),
        oci.core.models.IngressSecurityRule(
            protocol="6", source="0.0.0.0/0",
            tcp_options=oci.core.models.TcpOptions(
                destination_port_range=oci.core.models.PortRange(min=25565, max=25565))),
        oci.core.models.IngressSecurityRule(
            protocol="6", source="0.0.0.0/0",
            tcp_options=oci.core.models.TcpOptions(
                destination_port_range=oci.core.models.PortRange(min=8123, max=8123))),
    ],
    egress_security_rules=[
        oci.core.models.EgressSecurityRule(protocol="all", destination="0.0.0.0/0")
    ]
)).data
sl_id = sl.id

# ── Step 7: Subnet ──
subnet = network.create_subnet(oci.core.models.CreateSubnetDetails(
    compartment_id=compartment_id,
    vcn_id=vcn_id,
    display_name="isracraft-subnet",
    availability_domain=ad_name,
    cidr_block="10.0.1.0/24",
    dns_label="mcserver",
    route_table_id=rt_id,
    security_list_ids=[sl_id]
)).data
subnet_id = subnet.id
oci.wait_until(network, network.get_subnet(subnet_id), "lifecycle_state", "AVAILABLE")
print(f"Subnet ready")

# ── Step 8: Read SSH public key ──
import os
ssh_pub_key = open(os.path.expanduser("~/.ssh/isracraft_key.pub")).read().strip()

# ── Step 9: Cloud-init script (auto-deploys IsraCraft on first boot) ──
cloud_init = """#!/bin/bash
apt-get update
apt-get install -y ca-certificates curl gnupg git
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg
chmod a+r /etc/apt/keyrings/docker.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | tee /etc/apt/sources.list.d/docker.list
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
git clone https://github.com/umnissan7/IsraCraft.git /opt/isracraft
cd /opt/isracraft
docker compose up -d --build
# Open OS firewall
iptables -I INPUT -p tcp --dport 25565 -j ACCEPT
iptables -I INPUT -p tcp --dport 8123 -j ACCEPT
iptables -I INPUT -p tcp --dport 22 -j ACCEPT
apt-get install -y iptables-persistent
netfilter-persistent save
echo "IsraCraft deployed!" >> /var/log/isracraft-setup.log
"""

import base64
cloud_init_b64 = base64.b64encode(cloud_init.encode()).decode()

# ── Step 10: Create the VM ──
print("Creating VM (ARM, 4 OCPUs, 24GB RAM - free tier)...")
instance = compute.launch_instance(oci.core.models.LaunchInstanceDetails(
    compartment_id=compartment_id,
    availability_domain=ad_name,
    display_name="isracraft",
    shape="VM.Standard.A1.Flex",
    shape_config=oci.core.models.LaunchInstanceShapeConfigDetails(
        ocpus=4,
        memory_in_gbs=24
    ),
    source_details=oci.core.models.InstanceSourceViaImageDetails(
        source_type="image",
        image_id=image_id,
        boot_volume_size_in_gbs=50
    ),
    create_vnic_details=oci.core.models.CreateVnicDetails(
        subnet_id=subnet_id,
        assign_public_ip=True,
        display_name="isracraft-vnic"
    ),
    metadata={
        "ssh_authorized_keys": ssh_pub_key,
        "user_data": cloud_init_b64
    }
)).data

instance_id = instance.id
print(f"VM launching... (ID: {instance_id[:40]}...)")
print("Waiting for VM to start (this takes ~2 minutes)...")

# Wait for RUNNING state
oci.wait_until(compute, compute.get_instance(instance_id), "lifecycle_state", "RUNNING",
               max_wait_seconds=300, succeed_on=["RUNNING"])

# ── Step 11: Get public IP ──
vnics = compute.list_vnic_attachments(compartment_id, instance_id=instance_id).data
vnic = network.get_vnic(vnics[0].vnic_id).data
public_ip = vnic.public_ip

print()
print("=" * 50)
print("  IsraCraft VM is LIVE!")
print("=" * 50)
print(f"  Public IP:      {public_ip}")
print(f"  Minecraft:      {public_ip}:25565")
print(f"  Dynmap:         http://{public_ip}:8123")
print()
print("  Server is deploying via Docker (~3 min)")
print("  Then connect in Minecraft with:")
print(f"  Server Address: {public_ip}")
print()
print(f"  SSH access: ssh -i ~/.ssh/isracraft_key ubuntu@{public_ip}")
print("=" * 50)

# Save IP to file for reference
with open("server-ip.txt", "w") as f:
    f.write(f"Public IP: {public_ip}\nMinecraft: {public_ip}:25565\nDynmap: http://{public_ip}:8123\n")
print("IP saved to server-ip.txt")
