# 两份制备的共同对易与两翼全量子测试

ising-max-10，Lacia。接[分离多圈 (1)](cascade.md)及其候选输入。以下 $P_b$ 用一份物理能量。第一节对一般有界元，不需要翻号、方向或低质量。几何以交换稿的零时面开方片表示。

## 一次局域操作

沿用多圈稿 $R,h,E,L,B,\beta,k$ 的全部范围。存在正规完全正收缩 $\mathcal T$，满足
$$
 \boxed{\begin{aligned}
       \mathcal T(X)&\in\mathcal M(B_R)',\\
       \mathcal T(A X A')&=A\mathcal T(X) A'
                    &&(A,A'\in\mathcal M(B_{R+h})'),\\
       \|(\mathcal T(X)-Y)P_B\|
        &\le \|(X-Y)P_E\|+ C_k L^{-k}\max(\|X\|,\|Y\|)
                    &&(Y\in\mathcal M(B_{R+h})').
 \end{aligned}}                                                       \tag{1}
$$
此式同时可用于两份伴随，误差分别按各自的低能输入计算。也可张量任意旁变量上的恒等映射，$P$ 只约束物理这一份，$Y$ 要求和扩大方片的代数对易。

取 $Jz=z\otimes\Omega$，用多圈的 $K_i$ 定义列收缩 $Vz=(K_i Jz)_i$，置
$$
                  \mathcal T(X)=V^*(\oplus_i X\otimes 1)V .
$$
对 $a\in\mathcal M(B_R)$，$Va=(\oplus_i 1\otimes a)V$，给首行。$K_i$ 的支撑给第二行，且 $\|(1-\mathcal T(1))P_B\|\le C_k L^{-k}$。列 $VP_B$ 在首份能量超过 $E$ 的部分至多 $C_k L^{-k}$，因为两份总能量更大。先估计 $\mathcal T(X-Y)P_B$，再用 $\mathcal T(Y)=Y\mathcal T(1)$ 即得 (1)。旁变量的结论由同一证明，不作有限秩截断。

## 一翼不变，另一翼移至第二份

设 $\mathcal A\subset\mathcal M(B_{R+h})'$。给定收缩 $X\in\mathcal A'$ 和 $Y\in\mathcal M(B_{R+h})'$，使
$$
            \|(X-Y)P_E\|+\|Y\Omega-Z\|\le\epsilon
$$
其中 $Z$ 为单位向量。则 $\mathcal T(X)$ 同时与 $\mathcal A$ 和 $\mathcal M(B_R)$ 对易，并有
$$
 \boxed{\quad
  \|\mathcal T(X)\Omega-Z\|+
      \|\omega_Z-\omega\|_{(\mathcal A\vee\mathcal M(B_R))_*}
                     \le C\epsilon+C_k L^{-k} .
    \quad}                                                           \tag{2}
$$
第一项直接由 (1)。第二项令 $C=\mathcal T(X)$，它已知与整个联合代数对易。因此对联合代数中任意收缩 $A$，
$$
     |\langle C\Omega,A C\Omega\rangle-\omega(A)|
             \le\langle\Omega,(1-C^*C)\Omega\rangle
             \le 2\|C\Omega-Z\|.
$$
再换回 $Z$ 即证 (2)。

## 具体两岸

对[增长能带 (1)](flank.md)（b41e9059）及其候选输入，取 $X=C_+$，$Y=C_-$，$\mathcal A$ 为完整右楔，$B_{R+h}$ 在左楔内。取 $E=N^\nu$。若 $N^{-b_*}\le h,\ R/h\le N^{b_*}$ 且 $b_*$ 足够小，则 $L=E h$ 有共同正幂下盖，(2) 的几何误差可压成任意给定的负幂。因此源本身的低带差有多小，两翼**全量子**联合态差就有多小，容许两翼间隔为 $N$ 的小逆幂。需在两侧同时给出任意局域收缩时，可替代[混合代数 (3)](mixed.md)。不要求把整个平面原本的低带转化为零向能带。
