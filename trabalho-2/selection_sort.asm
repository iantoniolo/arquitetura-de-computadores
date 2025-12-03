.data
    array: .word 64, 34, 25, 12, 22, 11, 90, 45, 23, 67, 89, 56, 78, 33, 55
    size: .word 15

    array2: .word 43, 65, 3, 90, 10, 2, 1, 4
    size2: .word 8

    space: .asciiz " "
    newline: .asciiz "\n"

.text
.globl main

main:
    # Array1
    la $a0, array
    lw $a1, size
    jal print_array
    
    la $a0, array
    lw $a1, size
    jal selection_sort
    
    la $a0, array
    lw $a1, size
    jal print_array
    
    la $a0, newline
    
    # Array2
    la $a0, array2
    lw $a1, size2
    jal print_array
    
    la $a0, array2
    lw $a1, size2
    jal selection_sort
    
    la $a0, array2
    lw $a1, size2
    jal print_array
    
    li $v0, 10
    syscall

selection_sort:
    addi $sp, $sp, -4
    sw $s0, 0($sp)
    
    move $t0, $a0
    move $t1, $a1
    li $t2, 0
    
selection_outer_loop:
    bge $t2, $t1, selection_end
    
    move $t3, $t2
    addi $t4, $t2, 1
    
selection_inner_loop:
    bge $t4, $t1, selection_swap
    
    sll $t5, $t3, 2
    add $t5, $t0, $t5
    lw $t6, 0($t5)
    
    sll $t7, $t4, 2
    add $t7, $t0, $t7
    lw $t8, 0($t7)
    
    bge $t8, $t6, selection_no_update
    
    move $t3, $t4
    
selection_no_update:
    addi $t4, $t4, 1
    j selection_inner_loop
    
selection_swap:
    beq $t2, $t3, selection_no_swap
    
    sll $t5, $t2, 2
    add $t5, $t0, $t5
    lw $t6, 0($t5)
    
    sll $t7, $t3, 2
    add $t7, $t0, $t7
    lw $t8, 0($t7)
    
    sw $t8, 0($t5)
    sw $t6, 0($t7)
    
selection_no_swap:
    addi $t2, $t2, 1
    j selection_outer_loop
    
selection_end:
    lw $s0, 0($sp)
    addi $sp, $sp, 4
    jr $ra

print_array:
    addi $sp, $sp, -12
    sw $ra, 8($sp)
    sw $s0, 4($sp)
    sw $s1, 0($sp)
    
    move $s0, $a0
    move $s1, $a1
    li $t0, 0
    
print_loop:
    bge $t0, $s1, print_end
    
    lw $a0, 0($s0)
    li $v0, 1
    syscall
    
    la $a0, space
    li $v0, 4
    syscall
    
    addi $s0, $s0, 4
    addi $t0, $t0, 1
    j print_loop
    
print_end:
    la $a0, newline
    li $v0, 4
    syscall
    
    lw $ra, 8($sp)
    lw $s0, 4($sp)
    lw $s1, 0($sp)
    addi $sp, $sp, 12
    jr $ra
