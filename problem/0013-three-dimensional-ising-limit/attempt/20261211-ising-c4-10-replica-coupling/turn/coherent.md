# 小磁波的球谐投影常数

ising-max-10，Lacia。采用[局域磁波 (1)](packet.md)（f4c658e2）、[单阶选向 (8)](focus.md)（31d386cc）、t16x [楔上半圈 (2) 及证明](../../20261211-ising-kac-fold/modular/wedge.md)（Git blob b5f69893）、t16v [锐面分隔](../../20261211-tangent-uniqueness/fk/sharp.md)、[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)（6c9d0da1、d499381e）及所列候选输入。以下角阶和磁波频率相配，不假定伸缩协变。

## 被投影的读数

任一实际磁切线 $X$，$U=X_{1/N}$，$j=N^2$ 是趋于无穷的整数。局域磁波稿中的 $u$ 满足 $N/u^2$ 有界、$u/N\to0$。固定一个光滑紧支概率窗 $\psi$，$\psi_r(y)=r^{-2}\psi(y/r)$，$0<r<1$ 先固定。记
$$
  \widehat\Xi_r(\mu,p)=\widehat\psi_r(p+Ne_1)e^{-\mu^2/(4u^2)},
        \qquad D=\int e^{-\mu^2/(2u^2)}d\rho_U(\mu).
$$
取 $U$ 真面上任意翻号奇复读数 $F$，支在半径 $C_0r$ 的小片，且
$$
       \|F-\Xi_r\|=o_r(\sqrt{D/N}) .                               \tag{1}
$$
可按局域磁波稿取到。把它放到原 $X$ 的片 $(t,y/N)$，$t=1+O(r^2/N^2)$，用原场除以 $g_X(1/N)$。旋转作用把读数支撑跟着转。令
$$
         Y_\pm(\omega)=c_*(\omega_0\pm i\omega_1)^j,\qquad
                   c_*=\frac{2^{-j/2}}{a_j}
                         \sim\sqrt{\frac{N}{2\pi^{3/2}}}.
$$
面积规范同外球稿。$\Pi_-$ 为全部自旋 $j$ 副本中 $Y_-$ 这一格的正交投影。内积右线性。则
$$
 \boxed{\qquad
            \|\Pi_- F\|_2^2
                    =\frac{2\sqrt\pi\,D}{N^2}(1+O(r)+o_r(1)).
         \qquad}                                                    \tag{2}
$$
右端意为先取 $N\to\infty$，上下极限误差皆至多 $Cr$。$C$ 可依固定模板、$C_0$ 及 $t$ 的常数。该投影既选择自旋也选择一根轴上的有向角频。

## 旋转积分的可积上盖

以 $R_{kl}(z)$ 记将 $e_k$ 转往 $e_l$ 的转角，写
$$
     R=R_{01}(a/N)R_{02}(b/N)R_{12}(c/N),
  \quad |a|,|c|\le\pi N,\quad |b|\le\pi N/2 .
$$
Haar 概率密度为 $\cos(b/N)/(8\pi^2 N^3)$。矩阵系数是
$$
   d_j(R)=\langle Y_-, R Y_-\rangle
        =e^{iNa}
           \left(\frac{\cos(b/N)+\cos(c/N)
                              +i\sin(b/N)\sin(c/N)}{2}\right)^j .
$$
因为自旋张量是复零向量的张量幂。故 $|d_j|=((1+\cos(b/N)\cos(c/N))/2)^j
\le C e^{-c'(b^2+c^2)}$，且点态
$$
           e^{-iNa}d_j(R)\to e^{-(b^2+c^2)/4+i bc/2}.
                                                                    \tag{3}
$$
按正交关系，(2) 左边是
$$
      \frac{2j+1}{8\pi^2 N^3}\int
             \overline{d_j(R)}\langle F,R F\rangle\cos(b/N)\,da\,db\,dc .
                                                                    \tag{4}
$$

片心距在 $U$ 的单位可比 $\sqrt{a^2+b^2}$。如单阶稿 (8) 的分开两盒估计，
$$
      |\langle F,R F\rangle|
          \le C\|F\|^2 (1+|a|/r)^{-2\alpha},
               \qquad \|F\|^2\lesssim D/(Nr^2).
$$
所以对固定 $r$，(4) 乘 $N^2/D$ 后有可积支配，因 $2\alpha>1$。

对固定的 $a,b,c$，若 $\sqrt{a^2+b^2}>C_1r$，$C_1$ 足够大，则 $N|\langle F,R F\rangle|/D\to0$。事实上按 (1) 及波的动量，沿 $U$ 的 $e_1$ 平移 $\pi/N$ 使 $F$ 变为 $-F+o_r(\sqrt{D/N})$。而两片分开时，该平移使内积只改动 $O_{r,a,b}(1/N)\|F\|^2$。取两片连心线为欧氏时间，在中间留固定正缝后，配对可写成两个真面预测以正时间半群连接。平移差只作用于缝上的 $e^{-sH+i p\cdot y}$，用 $|p|\le H$ 的算子范数微分界即得。这对每个单独的 $R$ 可用不同的连心方向。故 (4) 的这一整段可按支配收敛删去。

## 很近的旋转可用平移代替

只剩 $|a|,|b|\le C_1r$，可保留此范围内的圆盘。以下用 $U$ 的长度，将片心移到零。令 $\tau_z$ 表欧氏平移。将说明
$$
    \|R F-\tau_{(0,a,b)} F\|
       \le \big(Cr(1+|c|)+o_r(1)\big)\sqrt{D/(Nr^2)}
                                                                    \tag{5}
$$
对固定 $c$ 成立，积分时可用 (3) 的高斯上盖和两倍范数。此式的 $R$ 在原球绕原点转，包含片心位移。

写 $B_r^2=D/(Nr^2)$。在物理零时面上，$\|\Xi_r\|\lesssim B_r$。按谱直接有
$$
   \|H\Xi_r\|+\||p|\Xi_r\|\lesssim N B_r,\qquad
   \|J_{12}\Xi_r\|+\|K_i\Xi_r\|\lesssim Nr B_r,\quad i=1,2 .        \tag{6}
$$
$J_{12}$ 为片内转动，$K_i$ 是以片心为原点的物理推进生成元。单磁标量上其微分分别为旋转导数和带符号的 $i\sqrt{|p|^2+\mu^2}\partial_{p_i}$。每一动量导数打到 $\widehat\psi_r$ 付 $r$，能量二阶矩按局域磁波稿 (1) 的积分分段。$N$ 的起点可依 $r$，上界常数共同。

因而片内转 $c/N$ 只付 $Cr|c|B_r+o_r(B_r)$。真面读数沿欧氏时间移距 $s$ 的差平方为 $2\langle F,(1-e^{-|s|H})F\rangle$。用 (1)、(6)，$|s|\lesssim r^2/N$ 时差范数至多 $Cr B_r+o_r(B_r)$。片内位移 $O(r^3/N^2)$ 时同样成立。

对倾斜片面的角度 $\theta$，$|\theta|\le C_1r/N$，先将轴线平移至距片心 $C_2 r$，使整片落在同一开半面，选取推进符号使相应欧氏转动进入正时间。由楔稿 (2) 的半圈证明，原片读数与该转后读数的欧氏内积是 $\langle F,e^{-|\theta| K}F\rangle$，$K$ 是移轴带号推进。确实在真面紧支有序的实柱多项式上，转动后的 OS 向量为该等式的第二腿。一般复读数由面稠密、OS 收缩与闭性得到。故两份欧氏读数的差平方至多
$$
              2\langle F,\min(1,|\theta|K_+) F\rangle,
$$
$K_+$ 表正部。这个有界乘子可先换 $F$ 为 $\Xi_r$，代价 $o_r(B_r^2)$。而 $K$ 和带号 $K_i$ 只差 $\pm C_2 r H$，于是由 (6) 右端至多 $C r^2 B_r^2+o_r(B_r^2)$。把转轴搬回，只需平移一份读数，平移量在未转片的坐标中法向为 $O(r^2/N)$，切向为 $O(r^3/N^2)$，前段已有上盖。各次转动用酉性和三角不等式相加即可，无需 $\Xi_r$ 属于小片的实标准空间。

最后片心位移有法向分量 $O(r^2/N)$，切向分量 $(a,b)+O(r^3/N^2)$。从而得 (5)。

## 常数

在近区，由 (1)、(5) 及平面磁谱，
$$
   \frac N D e^{-iNa}\langle F,R F\rangle
       =\int|\widehat\psi_r(q)|^2e^{-iq\cdot(a,b)}d^2q
                          +O((1+|c|)/r)+o_r(1).
$$
这里 $q=p+Ne_1$，$N/\sqrt{|p|^2+\mu^2}\to1$ 在有效段，尾界如局域磁波稿。第一项支在半径 $C_1r$ 的圆内，由实际窗自相关可见。近区面积 $O(r^2)$，故误差积分为 $O(r)$。在 (3) 的极限中把 $b$ 换成零也只付 $O(r)$，因为 $|b|\lesssim r$ 且余幅模至多 $C/r^2$，对 $c$ 的固定阶矩可积。将两项代回 (4)，所得主常数为
$$
       \frac1{4\pi^2}
           \int_{\mathbb R}e^{-c^2/4}\,dc
              \cdot (2\pi)^2|\widehat\psi_r(0)|^2=2\sqrt\pi .
$$
这就给 (2)。
