def reverse_complement(seq):
    complement = {'A':'T', 'T':'A', 'G':'C', 'C':'G'}
    return ''.join(complement[base] for base in reversed(seq.upper()))

def stimulate_PCR(template, forward_primer, reverse_primer, cycles):
    template = template.upper()
    fwd_ind = template.find(forward_primer.upper())
    rev_ind= template.find(reverse_complement(reverse_primer.upper()))
    
    if fwd_ind == -1:
        return "Forward primer is not present in template!!",0
    if rev_ind == -1:
        return "Reverse primer is not present in template!!",0
    
    #Amplicon is the size of the target DNA fragment that is copied, measured in base pairs (bp)
    
    amplicon = template[fwd_ind : rev_ind + len(reverse_primer)]

    # Number of copies after given cycle 
    copies= 2 ** cycles 
    
    print(f"Template:", template)
    print(f"Forward primer:", forward_primer )
    print(f"Reverse primer:", reverse_primer)
    print(f"Amplified fragment:", amplicon)
    print("Length of Amplicon:", len(amplicon), "bp")
    print(f"After {cycles} cycles, number of copies: {copies}")

    return amplicon, copies 

template_DNA = input("Enter template DNA: ")
forward_primer = input("Enter forward primer: ")
reverse_primer = input("Enter reverse primer: ")
cycles = int(input("Enter the number of cycles for PCR: "))

stimulate_PCR(template_DNA,forward_primer, reverse_primer, cycles)

#INPUT EXAMPLE 
#Enter template DNA: AGTACCTAGGATGCGTAACTGCTAGCTTACGGATCACCGATTCGTAG
#Enter forward primer: ATGCGT
#Enter reverse primer: CGAATC
#Enter the number of cycles for PCR: 4


# OUTPUT OF INPUT EXAMPLE 
#Template: AGTACCTAGGATGCGTAACTGCTAGCTTACGGATCACCGATTCGTAG
#Forward primer: ATGCGT
#Reverse primer: CGAATC
#Amplified fragment: ATGCGTAACTGCTAGCTTACGGATCACCGATTCG
#Length of Amplicon: 34 bp
#After 4 cycles, number of copies: 16
#('ATGCGTAACTGCTAGCTTACGGATCACCGATTCG', 16)





