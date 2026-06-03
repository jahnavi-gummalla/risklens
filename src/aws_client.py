import boto3


def get_client(service_name, region_name="us-east-1"):
    return boto3.client(service_name, region_name=region_name)


def get_resource(service_name, region_name="us-east-1"):
    return boto3.resource(service_name, region_name=region_name)