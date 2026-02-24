import time
class PageTableEntry:
    def __init__(self, ppn, valid=0, dirty=0):
      
        self.ppn = ppn      
   
        self.valid = valid  
      
        self.dirty = dirty  
    
        self.reference = 0  

    def update_status(self, v_bit, d_bit):

        self.valid = v_bit
        self.dirty = d_bit
      


class MemoryHardwareSim:
    def __init__(self):
        
 
        self.table = {
            10: PageTableEntry(ppn=10, valid=0, dirty=0)
        }

    def check_access(self, ppn_id):
        entry = self.table.get(ppn_id)
        print(f"\n[System] กำลังเข้าถึง Physical Page: {ppn_id}")
        
    
        if entry.valid == 0:
            print(f"สถานะ: [PAGE FAULT] เพราะ Valid bit เป็น {entry.valid}")
            print("กำลังดึงข้อมูลจาก Swap Space (Disk) มาลงใน RAM...")
            
            time.sleep(2) 
            
            entry.update_status(v_bit=1, d_bit=0)
            return ">>> ผลลัพธ์: โหลดข้อมูลเรียบร้อยแล้ว"
        
        return ">>> ผลลัพธ์: พบข้อมูลใน RAM (Memory Access Success)"


if __name__ == "__main__":
    sim = MemoryHardwareSim()
 
    print(sim.check_access(10))

    print(sim.check_access(10))