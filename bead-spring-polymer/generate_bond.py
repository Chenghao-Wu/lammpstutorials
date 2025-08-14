all_bonds = []

def generate_bond(number_chain,chain_length):
    bond_id=1
    for i_chain in range(number_chain):
        for i_bead in range(chain_length-1):
            # same bond type for this particular system, default 1
            _bond = [bond_id, 1, i_bead+i_chain*chain_length+1,i_bead+1+i_chain*chain_length+1]
            bond_id += 1
            all_bonds.append(_bond)
            
    return all_bonds
    
all_bonds = generate_bond(100,10)
with open('bonds.txt','w') as write_f:
    for _bond in all_bonds:
        write_f.write(f'{_bond[0]} {_bond[1]} {_bond[2]} {_bond[3]}\n')