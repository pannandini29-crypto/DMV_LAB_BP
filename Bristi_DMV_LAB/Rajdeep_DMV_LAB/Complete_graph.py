import networkx as nx
import matplotlib.pyplot as plt

def create_complete_graph():
    try:
        n = int(input("Enter the number of vertices (greater than 3): "))
        
        if n <= 3:
            print("Number of vertices must be greater than 3.")
            return
        
        # Create complete graph
        G = nx.complete_graph(n)
        
        # Draw the graph
        plt.figure(figsize=(6, 6))
        pos = nx.circular_layout(G)
        nx.draw(G, pos, with_labels=True, node_color='skyblue',
                node_size=800, font_size=12, font_weight='bold')
        
        plt.title(f"Complete Graph K{n}")
        plt.show()
    
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    create_complete_graph()
