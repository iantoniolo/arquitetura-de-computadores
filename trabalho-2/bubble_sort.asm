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
    la $a0, array
    lw $a1, size
    jal print_array
    
    la $a0, array
    lw $a1, size
    jal bubble_sort
    
    la $a0, array
    lw $a1, size
    jal print_array

    # array2
    la $a0, array2
    lw $a1, size2
    jal print_array
    
    la $a0, array2
    lw $a1, size2
    jal bubble_sort
    
    la $a0, array2
    lw $a1, size2
    jal print_array
    
    li $v0, 10
    syscall

bubble_sort:
    addi $sp, $sp, -4
    sw $s0, 0($sp)
    
    move $t0, $a0
    move $t1, $a1
    li $t2, 0
    
bubble_outer_loop:
    bge $t2, $t1, bubble_end
    
    li $t3, 0
    sub $t4, $t1, $t2
    addi $t4, $t4, -1
    
bubble_inner_loop:
    bge $t3, $t4, bubble_inner_end
    
    sll $t5, $t3, 2
    add $t5, $t0, $t5
    
    lw $t6, 0($t5)
    lw $t7, 4($t5)
    
    ble $t6, $t7, bubble_no_swap
    
    sw $t7, 0($t5)
    sw $t6, 4($t5)
    
bubble_no_swap:
    addi $t3, $t3, 1
    j bubble_inner_loop
    
bubble_inner_end:
    addi $t2, $t2, 1
    j bubble_outer_loop
    
bubble_end:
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