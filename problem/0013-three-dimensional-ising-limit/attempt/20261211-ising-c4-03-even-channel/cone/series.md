# 多个纵动量尺度共用一枚有界楔测试

ising-max-03，Lacia。题定模型的任意实际切线，$2ab=M^2+k^2$，右楔 $W=\{u<0<v\}$。采用[两正代表](pair.md)和[慢倍率稿](../remote/slow.md)的楔、局域性、换单位及正能谱前提。下文的 $j$ 走遍整数，允许所有彼此远隔的尺度合成。没有假设纵动量的对数分布紧。

## 四阶矩

取很小的开菱形 $O$，中心 $(u,v,y)=(-1,1,3)$，另取略大的 $O_1\Subset W$。写
$$
  R_j=2^j,\quad \lambda_j=R_j^{-2},\qquad
  D_j(u,v,y)=(u,R_j^2v,R_j y),\qquad b_j=b/\lambda_j.
$$
可使任意两枚不同的 $D_j O_1$ 严格类空分开。事实上除以较大的 $R_j^2$ 后，$|\Delta y|^2$ 至少为一，$2|\Delta u\Delta v|$ 一致小于一。取 $F_j\in\mathcal M(D_j O_1)$，假定在 $b_j$ 的共轭作用下按算子范数二次可微，元和前两阶导数的算子范数均至多 $C$。置 $A_j=i[b_j,F_j]$。对有限复系数表 $\sum|c_j|^2\le1$，$A=\sum c_j A_j$，有
$$
       \boxed{\qquad
           \|A\Omega\|+\|A^* A\Omega\|\le C' .
                   \qquad}                                         \tag{1}
$$
常数只读共同上盖。导数允许由更小开集支撑的元沿纵向紧磨光取得，保留各对支撑的余量。

记 $E_l=\mathbf1_{\lambda_l\le b<4\lambda_l}$。若 $x_j$ 满足
$\|E_l x_j\|\le C4^{-|l-j|}$ 且无 $b=0$ 部分，则 $\|\sum c_j x_j\|\le C'$，由二幂卷积和谱正交。$x_j=A_j\Omega$ 及 $A_j^*\Omega$ 均满足，由 $\|b_j^2 F_j\Omega\|\le C$ 和两个导数的伴随版本。因此 $v_j=\sum_{m>j}c_m A_m\Omega$ 满足
$$
    \|v_j\|\le C',\quad
    \|b_j^r v_j\|\le C\sum_{m>j}4^{j-m}|c_m|=:d_j
              \quad (r=1).
$$
对 $r=2$ 若要直接套同式，可对 $F_m$ 再要一阶导数。实际不必增加条件。把 $v_j$ 切成 $v_j^0=\mathbf1_{b_j\le1}v_j$ 和余项，余项范数至多 $d_j$，$\sum_j d_j^2\le C''$，故 $\sum\bar c_j A_j^*(v_j-v_j^0)$ 可用三角不等式。对主项，
$$
     A_j^*v_j^0=i b_j F_j^*v_j^0-iF_j^* b_j v_j^0 .
$$
末项仍由 $C d_j$ 支付。首项在 $E_l$ 的上盖仍是 $C'4^{-|l-j|}$，因为 $\|b_j^2 F_j^*v_j^0\|\le C'$ 由两次 Leibniz 展开得到。故 $\|\sum\bar c_j A_j^*v_j\|\le C'$。另半片将较硬纵频的元按类空性移到左边，交换 $A_j$ 与 $A_j^*$、共轭系数即可。对角项按 $\sum|c_j|^2$ 直接求和，得 (1)。

## 同一尺度的纵频窗

给定 $p\in C_c^\infty(0,\infty)$。若 $z_i$ 为变动实际切线上一致有界的向量列，且
$$
     \lim_\omega\sup_{C\in\mathcal M_i(W),\,\|C\|\le1}
                               |\langle C\Omega_i,z_i\rangle|=0 ,
$$
则
$$
 \boxed{\quad
      \lim_\omega \sum_{j\in\mathbb Z}
            \sup_{C\in\mathcal M_i(D_j O),\,\|C\|\le1}
         |\langle p(b_{i,j})C\Omega_i,z_i\rangle|^2=0 .
               \quad}                                              \tag{2}
$$
这里 $b_{i,j}=R_j^2 b_i$。选小开区间 $I$，使 $O+I e_v\Subset O_1$。任意 $\epsilon>0$ 可找 $h\in C_c^\infty(I;\mathbb C)$ 使
$$
    |p(x)-ix\widehat h(x)|\le\epsilon\min(x,x^{-1})
       \quad(x>0),\qquad \widehat h(x)=\int h(t)e^{itx}dt .           \tag{3}
$$
事实上 $(1+x^2)\widehat h(x)$ 在 $C_0([0,\infty))$ 中的线性空间稠密。若有限复测度 $\nu$ 消去它，则 $(1+x^2)\nu$ 的 Fourier 分布在 $I$ 上为零。令 $F(z)=\int e^{izx}d\nu(x)$，在上半面有界全纯且连续到边界。$F-F''=0$ 在 $I$ 的边界分布上，故边值在此为 $c_1 e^t+c_2 e^{-t}$，扣除该整函数后按零边值反射。于是半面内亦有此表示，有界迫两常数皆零，故 $\nu=0$。用稠密性逼近 $(1+x^2)p(x)/(ix)$（零点补零）即得 (3)。

对任意有限个近最优收缩 $C_j$ 取
$$
       F_j=\int h(t)e^{it b_j}C_j e^{-it b_j}\,dt .
$$
弱积分的范数微分上盖只读 $h$，$A_j\Omega=ib_j\widehat h(b_j)C_j\Omega$。由 (3) 及上节的二幂卷积，$\sum c_j (p(b_j)C_j\Omega-A_j\Omega)$ 的范数至多 $C_0\epsilon$，$C_0$ 与 $h$ 无关。又由 (1)
$$
      \|(A-A\mathbf1_{|A|\le T})\Omega\|
                          \le T^{-1}\|A^*A\Omega\|\le C_h/T .
$$
截后为范数至多 $T$ 的同楔元。先固定 $h,T$ 取列极限，再送 $T\to\infty,\epsilon\downarrow0$，对全部有限表和系数同时成立。由二次对偶即得 (2)。

## 标准正代表

特别地，若 $z_i$ 在右楔自然锥中且 $\langle z_i,\Omega_i\rangle\to_\omega0$，则可用 (2)。以 $J$ 为模共轭，$C$ 为楔收缩，有
$$
       |\langle z,C\Omega\rangle|^2
             \le \langle z,\Omega\rangle
                     \langle z,CJCJ\Omega\rangle
             \le \langle z,\Omega\rangle\|z\| .                      \tag{4}
$$
这是 $C\mapsto\langle z,CJCJ\Omega\rangle$ 的正半定二次型对 $1,C$ 作 Cauchy，正性由自然锥。对单侧假设的 (2)，不要求 $z_i$ 是正代表。
