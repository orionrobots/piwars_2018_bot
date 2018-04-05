$fn=8;
r = 38;
sqr = r * r;
l = 29;
slice_h = 3;
sw_h = 14;


module diff_cut(){
    translate([2*l-1,0,-10])
    difference(){
        cylinder(r=r, h=20);
        translate([-40,sw_h+1,0])cube([80,40,22]);
        translate([-40,-sw_h-40-1,0])cube([80,40,22]);
    }
}

difference(){
    
    union(){
        // part1 
        difference(){
        
            union(){
                cylinder(r=14,h=12);
                translate([0,0,-4])cylinder(r=36, h=8);
            }
            for (z = [0:90:360]){
                rotate([0,0,z]){
                    diff_cut();
                    translate([22,22,-4])screw();
                    translate([l,sw_h+5,0])rotate([90,0,0])cylinder(r=1.5, h= (sw_h+5) *2);
                }
            }   
            translate([0,0,-7])cylinder(r=14, h=5);
        
            translate([0,0,-0.05])cylinder(r=38, h=0.1);
        
            translate([0,0,-15])cylinder(r=3, h=30);
        }
        
        // part2
        translate([0,0,16])
        difference(){
            union(){
                cylinder(r=14,h=10);
                translate([0,0,-4])cylinder(r=36, h=8);
            }
            for (z = [45:90:360]){
                rotate([0,0,z]){
                    diff_cut();
                    translate([22,22,-4])screw();
                    translate([l,sw_h+5,0])rotate([90,0,0])cylinder(r=1, h= (sw_h+5) *2);
                }
            }   
            translate([0,0,-0.05])cylinder(r=38, h=0.1);
        
            translate([0,0,-15])cylinder(r=3, h=30);
        }
    }
    for (z = [0:90:360]){
        rotate([0,0,z]){
            translate([10,0,-3])screw(26.5);
        }
    }
}


module screw(h=5.5){
    cylinder(r=2.6, h=2);
    cylinder(r=1.55, h=100, $fn=10);
    translate([0,0,h])cylinder(r=3.6, h=2.7, $fn=6);
}




color("gray")
wheels();

module wheels(diff_offset=0){

difference(){
for (y = [0:slice_h:sw_h]){
    echo(y);
    sw_r = sqrt(sqr - y*y) - l ;
    echo(sw_r);
    for ( z = [0:90:360]){
        rotate([0,0,z]){
            translate([l,y+slice_h/2,0])rotate([90,0,0])cylinder(r=sw_r+diff_offset, h=slice_h+0.01);
            translate([l,-y+slice_h/2,0])rotate([90,0,0])cylinder(r=sw_r+diff_offset, h=slice_h+0.01);
        }
    }
    
    for ( z = [45:90:360]){
        rotate([0,0,z]){
            translate([l,y+slice_h/2,16])rotate([90,0,0])cylinder(r=sw_r+diff_offset, h=slice_h+0.01);
            translate([l,-y+slice_h/2,16])rotate([90,0,0])cylinder(r=sw_r+diff_offset, h=slice_h+0.01);
        }
        
    }
}
    for ( z = [0:90:360])
        rotate([0,0,z])
            translate([l,25,0])rotate([90,0,0])cylinder(r=1.5,h=50);

    for ( z = [45:90:360])
        rotate([0,0,z])
            translate([l,25,16])rotate([90,0,0])cylinder(r=1.5,h=50);


}
}
