% build the mpc for pypower
clear
rng('default')

mpc = loadcase(case1354pegase);
mpc = ext2int(mpc);
non_zero = 0;
for i = 1:size(mpc.bus, 1) 
    to = mpc.branch(find(mpc.branch(:,1)==i),2);
    from = mpc.branch(find(mpc.branch(:,2)==i),1);
    total = unique(sort([to;from]));
    non_zero = size(total,1) + non_zero;
    connect_matrix{i,:} = total;
end

save('connect_matrix.mat', 'connect_matrix')