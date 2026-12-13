# 两个切面鞅的增量和不对齐反测

ising-max-10，Lacia。前节用[奇偶切面 (1)–(5)](surface.md)（a18eed10）及所列候选输入。后节只有有限状态链，不是 Ising。检验的是能否仅从径向切面相容和两端方向信息推出两个有号读数在同一张面成比例。

## 嵌套区域

取依次嵌套的有限切面 $D_i$，沿用 $Z_i,Y_i$，$z_i=E Z_i^2,\ y_i=E Y_i^2$。写
$$
          a_i=Z_{i+1}-Z_i,\qquad b_i=Y_i-Y_{i+1},\qquad
                       H_{ij}=E[Z_iY_j] .
$$
则 $a_i$ 彼此正交，$b_i$ 彼此正交，且
$$
 \boxed{\begin{aligned}
       \|a_i\|_2^2&=z_{i+1}-z_i,\qquad
       \|b_i\|_2^2=y_i-y_{i+1},\\
       E[a_i b_j]&=H_{i+1,j}-H_{i,j}-H_{i+1,j+1}+H_{i,j+1},\\
       E[a_i b_j]&=0\quad(i>j),\qquad E[a_i b_i]=H_{i,i+1}-1 .
 \end{aligned}}                                                     \tag{1}
$$
因为 $H_{ij}=1$ 在 $i\ge j$ 恒成立。特别 $i<j$ 时
$$
            |1-H_{ij}|\le\sqrt{(z_j-z_i)(y_i-y_j)} .
$$
把 $E[a_i b_j]$ 各除两份标准差，忽略零项所得上三角矩阵的算子范数至多一。对相距充分远的同心切面，$H_{ij}\sim z_i y_j$，但不能没有误差地沿用到相邻面。

## 八个状态

取平稳 Markov 链 $V_i=(x_i,y_i',w_i)$，三坐标为符号，每个时刻边际为八点均匀律。此节 $y'$ 是坐标名，$y_i$ 仍为上面的二次矩。对单个状态写
$$
        f=x+y',\quad g=x,\quad u=y'+w,\quad v=-x+y'-w .
$$
转移核相对于均匀律的密度为
$$
       P(s,t)=1+\lambda f(s)g(t)+\nu u(s)v(t),\qquad
                    \lambda=1/32,\quad \nu=1/8.
$$
每项至少 $1-2\lambda-6\nu>0$，行列均值均一，整体符号翻转不改转移。用均匀内积，有
$\langle f,g\rangle=1,\ \langle g,u\rangle=\langle f,v\rangle=\langle u,v\rangle=0$。
故 $P f=\lambda f,\ P^*g=\lambda g$，并有精确的
$$
            P^k(s,t)=1+\lambda^k f(s)g(t)\qquad(k\ge2)              \tag{2}
$$
（按密度读）。取 $i\ge0$，$\eta=x_0,\ S_i=\lambda^{-i}$，
$$
                Z_i=S_i f(V_i),\qquad
                Y_i=S_i^{-1}g(V_i)=E[\eta\mid V_j:j\ge i] .
$$
这两份鞅在同一状态上，均有所有阶的矩比较，$E[Z_iY_i]=1$。任意 $t\ge i+2$，$E[x_t\mid V_j:j\le i]/E[\eta x_t]=Z_i$，故单一远色标也可精确重建。(2) 给相对密度的精确奇部，恰为 $Z_i Y_t$。若把一步尺度倍率取为 $2^{10}$，$S_i$ 是该半径的平方根。

然而各层 $z_i y_i=2$，两份鞅并不成比例。且
$$
          H_{i,i+1}=\lambda(2\lambda-\nu)<0,\qquad
          H_{i,i+k}=2\lambda^{2k}>0\quad(k\ge2).
$$
故即使远段传递到第二步便精确秩一，近层换序配对未必非负。取 $\nu=0$ 时连第一步也精确秩一，$z_i y_i$ 仍等于二。反测缺少同一个空间图上不嵌套切面的局部拼接、原格空间反射和磁插入的 Ward 规范。它只排除单条嵌套链上上述性质的单独使用。
