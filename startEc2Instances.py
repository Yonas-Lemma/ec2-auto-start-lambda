def lambda_handler(event, context):
    ec2 = boto3.resource('ec2')
    instances = ec2.instances.all()

    for instance in instances:
        state = instance.state['Name']
        if state == 'stopped':
            try:
                instance.start()
                print(f'Started instance {instance.id}')
            except Exception as e:
                print(f'Error starting instance {instance.id}: {e}')
