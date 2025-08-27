from qrngtools.qrng import (
    get_random_bit,
    get_random_bits,
    get_random_int,
    get_random_float,
    get_random_bytes,
    get_random_bool,
    get_random_choice,
    get_random_sample,
    get_random_string,
    get_random_uuid,
    get_random_bit_array,
    get_random_coin,
    get_random_dice,
    get_random_prime,
    get_random_otp,
    get_random_gauss,
    get_random_float_array,
    get_random_matrix,
)
def main():
    print(f"Random Float Array (5): {get_random_float_array(5)}")
    print(f"Random Matrix (3x3): {get_random_matrix(3, 3)}")
    print(f"Random Float Array (5): {get_random_float_array(5)}")
    print(f"Random Matrix (3x3): {get_random_matrix(3, 3)}")
    print("\n--- Quantum RNG Function Demo ---\n")
    print(f"Random Bit: {get_random_bit()}")
    print(f"Random Bits (8): {get_random_bits(8)}")
    print(f"Random Int (max 100): {get_random_int(100)}")
    print(f"Random Float: {get_random_float()}")
    print(f"Random Gaussian (mu=0, sigma=1): {get_random_gauss()}")
    print(f"Random Bytes (4): {get_random_bytes(4)}")
    print(f"Random Bool: {get_random_bool()}")
    print(f"Random Choice ([A, B, C]): {get_random_choice(['A', 'B', 'C'])}")
    print(f"Random Sample ([1,2,3,4,5], k=3): {get_random_sample([1,2,3,4,5], 3)}")
    print(f"Random String (length 8): {get_random_string(8)}")
    print(f"Random UUID: {get_random_uuid()}")
    print(f"Random Bit Array (5): {get_random_bit_array(5)}")
    print(f"Random Coin: {get_random_coin()}")
    print(f"Random Dice (sides=6): {get_random_dice(sides=6)}")
    print(f"Random Prime (bits=8): {get_random_prime(8)}")
    print(f"Random OTP (6 digits): {get_random_otp(6)}")
if __name__ == "__main__":
    main()