def parse_set(text):                                                                    
    items = [item.strip() for item in text.split(",") if item.strip()]
    return set(items)


def compute_set_operations(set_a, set_b) :
    return {
        "union": set_a | set_b,                          
        "intersection": set_a & set_b,                                  
        "difference_a_b": set_a - set_b,                                       
        "difference_b_a": set_b - set_a,                                       
        "symmetric_difference": set_a ^ set_b,                                
    }

def main () :
    print("=== Set Operation Apption (Discrete Structure) ===")
    raw_a = input("Enter elements of Set A : ")
    raw_b = input("Enter elements of Set B : ")

    set_a = parse_set(raw_a)
    set_b = parse_set(raw_b)
      
    results = compute_set_operations(set_a, set_b)

    print("\n--- Sets ---")
    print(f"Set A = {sorted(set_a)}")
    print(f"Set B = {sorted(set_b)}")

    print("\n--- Results ---")
    print(f"Union (A U B  )              = {sorted(results['union'])}")
    print(f"Intersection (A ∩ B)         = {sorted(results['intersection'])}")
    print(f"Difference (A - B )          = {sorted(results['difference_a_b'])}")
    print(f"Difference (B - A)           = {sorted(results['difference_b_a'])}")
    print(f"Symmetric Difference (A △ B )= {sorted(results['symmetric_difference'])}")


if __name__ == "__main__":
    main() 

