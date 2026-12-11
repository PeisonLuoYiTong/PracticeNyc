class Pc:
    def __init__(self, gpu, cpu, ram, storage, harddrive:str="SSD/HHD"):
        self.gpu = gpu
        self.cpu = cpu
        self.ram = ram
        self.storage = storage
        self.harddrive = harddrive.upper()

    def turn_on(self):
        print("Initializing...")

    def turn_off(self):
        print("Shutting Down...")

    def statistics(self):
        print(f"Cpu: {self.cpu}")
        print(f"Gpu: {self.gpu}")
        print(f"Ram: {self.ram}")
        print(f"Storage: {self.storage}")
        print(f"Hard Drive: {self.harddrive}")

pc1 = Pc("Geforce RTX 4060", "Intel Gen 7", "32GB", "1TB", "SSD")

print("This Computer's Statistics:")
print(pc1.cpu, pc1.gpu, pc1.ram, pc1.storage, pc1.harddrive,)

pc2 = Pc("Integrated Graphics Card", "Intel Gen 5", "16GB", "512GB", "SSD")

# print("This Computer's Statistics:")
# print(f"Cpu: {pc2.cpu}")
# print(f"Gpu: {pc2.gpu}")
# print(f"Ram: {pc2.ram}")
# print(f"Storage: {pc2.storage}")
# print(f"Hard Drive: {pc2.harddrive}")

pc3 = Pc("Nvidia Geforce RTX 5080", "Intel Gen 7", "32GB", "1tb", "SSD")

print("This Computer's Statistics:")
pc3.statistics()