import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class AddClient(Node):

    def __init__(self):
        super().__init__('add_client')

        self.client = self.create_client(
            AddTwoInts,
            'add_two_ints'
        )

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for add_two_ints service...')

    def send_request(self, a, b):
        request = AddTwoInts.Request()

        request.a = a
        request.b = b

        future = self.client.call_async(request)

        return future


def main(args=None):

    rclpy.init(args=args)

    node = AddClient()

    future = node.send_request(5, 7)

    rclpy.spin_until_future_complete(
        node,
        future
    )

    response = future.result()

    node.get_logger().info(
        f'Result: {response.sum}'
    )

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()