# 单层插入在三个面点上的一次、三次与五次恒等式

**候选，Lacia，ising-05。** 取任意实际归一切线 $X$ 及独立同律 $Y$，$D=X-Y$，$S=X+Y$。用 10 端[面荷 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)、[反对称流 (1)](../../20261211-ising-c4-10-replica-coupling/plane/current.md)、[全高度积分 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/boundary/flux.md)及其候选前提。记 $\ell=\mathcal L_X$，$\Lambda=\mathcal L_+$。此页先在一枚正高度固定后计算，允许高度依赖的常数。

## 单层的限制

给互异面点 $i,j,k$ 写 $X_i=X(i,0)$，$K_{ij}=K(|i-j|)=E[X_iX_j]$，$m=\ell[X_iX_jX_k]$。令
$$
             P=D_iD_jD_k,\qquad
             V_{ij}=[D_i^2]D_j,\qquad
             W_{ij|k}=[D_i^2][D_j^2]D_k .
$$
方括号表示在分离的配对中，把该槽换成趋点的非负光滑面概率窗 $\rho$，用 $D(\rho)^2-2E X(\rho)^2$。取极限后
$$
                        [D_i^2]=-2X_iY_i .                         \tag{1}
$$
这是[短磁对 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)的直接应用。每份中心化平方投到固定正距外的范数趋零，交叉项两层分别投影为点。几个点的固定小壳互离，故可同时使用。没有在场的概率空间逐点定义平方。

若 $Z$ 是单层翻号偶插入，令
$$
       B(G)=\tfrac12\Lambda[(Z_X-Z_Y)G(D)]=\Lambda[Z_X G(D)]
$$
对奇 $G$ 成立。假设 $Z$ 在单层中已中心化，且与所用面点分离，所需配对存在、水平平移不变。典型情形为先逐点用 $Z=2t\Theta(z,t)$ 再在 $z$ 上积分，恰给 10 端的 $B_t^\Theta$。设
$$
             a=B(D_i),\qquad M_{ij}=E[Z_X X_iX_j],
             \qquad N=\ell[Z_X X_i X_j X_k].
$$
其中 $a=\ell[Z_X X_i]$ 与位置无关。直接展开两层，得到
$$
 \begin{aligned}
 B(V_{ij})/2 &= K_{ij}a-M_{ij},\\
 B(W_{ij|k})/4 &= K_{ij} N-m M_{ij},\\
 B(P)&=N+\sum_{uv=ij,ik,jk}(K_{uv}a-M_{uv}).
 \end{aligned}                                                       \tag{2}
$$
对于 $B_t^\Theta$，每项都可按分离壳表示先取窄窗，再在水平位置积分。大水平距离 $s$ 时应力外预测为 $O(s^{-3})$，局部奇乘积预测到 $cs$ 壳是 $O(g(s))$，抵消合并区域的远荷 $O(1/g(s))$。局部偶乘积无远荷时只需有界。近处由固定正高度、(1) 与各点固定小壳控制。这些上盖使 (2) 在整面积分后仍成立。

消去 $M,N$ 定义检验
$$
 \boxed{\begin{aligned}
  \mathcal C_{ij|k}(B)
     &=\frac{B(W_{ij|k})/4-m B(V_{ij})/2}{K_{ij}}
           - B(P)+\sum_{uv=ij,ik,jk}B(V_{uv})/2 +m B(D_i),\\
  \mathcal C_{ij|k}(B_t^\Theta)&=0 .
 \end{aligned}}                                                       \tag{3}
$$
同样适用于满足上述约定的全部单层插入。对照 10 端普通梯度 $q(G)=E\int\nabla G$，有 $q(V_{ij})=4K_{ij}$，$q(W_{ij|k})/4=K_{ij}^2+2K_{ij}(K_{ik}+K_{jk})$，$q(P)=2\sum K_{uv}$。于是 $\mathcal C_{ij|k}(q)=2\sum K_{uv}-K_{ij}-m$，不能对全部三角形为零。求导时方括号内的减项保持固定，只在展开梯度后用 (1)。

## 双层检验的核

写 $x=(z,t)$，$t>0$，令
$$
 \begin{aligned}
   k_i(x)&=K(|x-(i,0)|),\\
   L_{ij}(x)&=\ell[X(x)X_iX_j],\quad B_{ij}(x)=L_{ij}(x)-K_{ij},\\
   F(x)&=E[X(x)X_i X_j X_k],\\
   \mathcal W_t(f,g)
       &=\frac1{2\pi t K(t)}
             \int_{\mathbb R^2}(f\,\partial_t g-g\,\partial_t f)(z,t)\,d^2z .
 \end{aligned}
$$
$B_{ij}$ 是一个函数，勿与单层泛函 $B$ 混用。由 10 端[法向流定义 (1)](../../20261211-ising-c4-10-replica-coupling/plane/current.md)及独立性，
$$
 \begin{aligned}
  I_t(D_i)&=\mathcal W_t(k_i,1)=1,\\
  I_t(V_{ij})/2&=\mathcal W_t(k_i,L_{ij}),\\
  I_t(W_{ij|k})/4&=\mathcal W_t(F,L_{ij}),\\
  I_t(P)&=\mathcal W_t(F,1)+
            \sum_{uv=ij,ik,jk}\mathcal W_t(k_{\mathrm{opp}(uv)},L_{uv}).
 \end{aligned}                                                       \tag{4}
$$
$\mathrm{opp}(uv)$ 为三点中剩下的一点。例如 $W_{ij|k}/4$ 在 (1) 后是 $X_iX_jY_iY_j(X_k-Y_k)$。远腿落在能给奇乘积的层，故 $\Lambda$ 对 $-(\partial_t X)Y$ 的两项正是 $-L_{ij}\partial_t F+F\partial_t L_{ij}$。积分均绝对收敛。远处 $F,k_i$ 是 $O(K(s))$，高度导数多一份 $1/s$。$L_{ij}$ 有界，导数为 $O(1/s)$，以上均可把固定标记群与面外磁点先投到尺度 $s$ 的分离壳。由 $K(s)\lesssim s^{-2\alpha}$、$2\alpha>1$ 即可。窄窗和方括号极限到 (4) 用同一上盖，先将各固定近标投到小壳。水平反射交换 $i,j$ 后给 $I_t(V_{ij})=I_t(V_{ji})$。

代入 (3)，常数项由 $\mathcal W_t(k_i,1)=1$ 抵消。取 $ij$ 为指定边，另两边为 $ik,jk$，合并后得到
$$
 \boxed{\begin{aligned}
   \mathcal C_{ij|k}(I_t)
   &=\frac1{K_{ij}}\mathcal W_t\left(
           F-K_{ij}k_k-(m-K_{ij})k_i,\ B_{ij}\right)\\
   &\quad+\mathcal W_t(k_j-k_i,\ B_{jk}-B_{ik}) .
 \end{aligned}}                                                       \tag{5}
$$
这里 $k_k$ 是下标为点 $k$ 的函数。第一行只留一枚中心化磁对，第二行保留两次位置差。两项都必需。下页用[热插入与方向差](obstruction.md)证明，除至多离散的正高度外，总有三点使 (5) 非零。
