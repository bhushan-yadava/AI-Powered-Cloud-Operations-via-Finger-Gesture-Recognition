from flask import Flask, request, jsonify
import boto3

app = Flask(__name__)

# Create EC2 client
ec2 = boto3.client("ec2", region_name="us-east-1")  # change region if needed

# Replace this with your EC2 instance ID(s)
INSTANCE_ID = "i-xxxxxxxxxxxxxxxxx"

@app.route("/gesture", methods=["POST"])
def gesture_handler():
    data = request.get_json()
    gesture = data.get("gesture")

    if not gesture:
        return jsonify({"error": "No gesture provided"}), 400

    try:
        if gesture == "start_instance":
            ec2.start_instances(InstanceIds=[INSTANCE_ID])
            return jsonify({"status": f"Instance {INSTANCE_ID} started"})

        elif gesture == "stop_instance":
            ec2.stop_instances(InstanceIds=[INSTANCE_ID])
            return jsonify({"status": f"Instance {INSTANCE_ID} stopped"})

        elif gesture == "list_instances":
            response = ec2.describe_instances()
            instances = []
            for reservation in response["Reservations"]:
                for instance in reservation["Instances"]:
                    instances.append({
                        "InstanceId": instance["InstanceId"],
                        "State": instance["State"]["Name"],
                        "Type": instance["InstanceType"]
                    })
            return jsonify({"instances": instances})

        else:
            return jsonify({"error": "Unknown gesture"}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
