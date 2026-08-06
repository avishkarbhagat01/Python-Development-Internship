class MobilePhone:

    def __init__(self, screen_type, network_type, dual_sim,front_camera, rear_camera, ram, storage):

        self.screen_type = screen_type
        self.network_type = network_type
        self.dual_sim = dual_sim
        self.front_camera = front_camera
        self.rear_camera = rear_camera
        self.ram = ram
        self.storage = storage

    def make_call(self):
        print("Making a phone call...")
    def receive_call(self):
        print("Receiving a phone call...")
    def take_a_picture(self):
        print("Taking a picture...")

class Apple(MobilePhone):

    def __init__(self, model, screen_type, network_type,dual_sim, front_camera, rear_camera, ram, storage):
        super().__init__(screen_type, network_type, dual_sim,front_camera, rear_camera,ram, storage)
        self.model = model

    def display_info(self):

        print("\n----- Apple Phone -----")
        print("Model:", self.model)
        print("Screen Type:", self.screen_type)
        print("Network Type:", self.network_type)
        print("Dual SIM:", self.dual_sim)
        print("Front Camera:", self.front_camera)
        print("Rear Camera:", self.rear_camera)
        print("RAM:", self.ram)
        print("Storage:", self.storage)

class Samsung(MobilePhone):

    def __init__(self, model, screen_type, network_type,dual_sim, front_camera, rear_camera,ram, storage):
        super().__init__(screen_type, network_type, dual_sim,front_camera, rear_camera,ram, storage)
        self.model = model

    def display_info(self):

        print("\n----- Samsung Phone -----")
        print("Model:", self.model)
        print("Screen Type:", self.screen_type)
        print("Network Type:", self.network_type)
        print("Dual SIM:", self.dual_sim)
        print("Front Camera:", self.front_camera)
        print("Rear Camera:", self.rear_camera)
        print("RAM:", self.ram)
        print("Storage:", self.storage)

iphone1 = Apple("iPhone 15","Touch Screen","5G",False,"12MP","48MP","6GB","128GB")
iphone2 = Apple("iPhone 14","Touch Screen","5G",False,"12MP","48MP","4GB","64GB")

samsung1 = Samsung("Galaxy S24","Touch Screen","5G",True,"12MP","50MP","8GB","256GB")
samsung2 = Samsung("Galaxy A35","Touch Screen","5G",True,"13MP","50MP","6GB","128GB")

iphone1.display_info()
iphone1.make_call()
iphone1.receive_call()
iphone1.take_a_picture()
iphone2.display_info()

samsung1.display_info()
samsung1.make_call()
samsung2.display_info()
samsung2.take_a_picture()