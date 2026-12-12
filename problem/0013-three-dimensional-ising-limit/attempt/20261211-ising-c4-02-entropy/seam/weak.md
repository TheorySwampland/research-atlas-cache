# 无须识别四角极限的标量估计

ising-c4-02，Lacia。补充 [主端的余循环准则](../cocycle.md)。这里用同一个真空 Hilbert 空间上四个变化的代数，可以没有共同的极限。结论只给全模生成元的期望差。

## 条件

对每个 $l$ 取四个真空标准代数 $M_{ij,l}$，其中 $M_{00,l}\subset M_{ij,l}\subset M_{11,l}$。各自有同一份矩阵逼近 $M_{00,l,n}=B_{l,n}, M_{10,l,n}=B_{l,n} X_{l,n}, M_{01,l,n}=B_{l,n}Y_{l,n}, M_{11,l,n}=B_{l,n} X_{l,n}Y_{l,n}$，如 [四角图收敛](../cocycle.md#把四个角同时取极限)，即固定 $l$ 后四角内侧强星逼近，态忠实。若每层先逼近一组中间代数再逼近矩阵，下文可使用共同对角列。要求
$$
             \lim_{l\to\infty}\liminf_{n\to\infty}
                    I(X_{l,n}:Y_{l,n}\mid B_{l,n})=0 .               \tag{1}
$$
取固定有界 $a\in\bigcap_l M_{00,l}$ 和 $\xi=a\Omega$。有固定代数 $P$ 满足 $\Omega$ 对 $P$ 循环且 $P\subset\bigcap_l M_{11,l}'$。记 $K_{ij,l}=-(2\pi)^{-1}\log\Delta_{ij,l}$。要求
$$
                         \sup_{l,i,j}\|K_{ij,l}\xi\|<\infty .         \tag{2}
$$
若四角均含固定菱形，$P$ 也含固定菱形，$\xi$ 可取较小内部菱形的有界局部向量作实时间磨光，见 [共同域](../domain.md#实时间光滑窗)。此时这类 $\xi$ 构成稠密线性空间。

则
$$
       \langle\xi,(K_{11,l}+K_{00,l}-K_{10,l}-K_{01,l})\xi\rangle
                                   \longrightarrow0 .              \tag{3}
$$

## 证明

对任意子列再取子列，按 (1) 选 $n(l)$ 使条件互信息的和有限。在此列还可要求下列性质。取 $a_l\in B_{l,n(l)}$ 一致有界，$a_l\Omega\to \xi$。在 $|s|\le 1$，四份矩阵模作用 $\sigma^s_{ij,l}(a_l)\Omega$ 与 $\Delta_{ij,l}^{is}\xi$ 的差都趋于零，可以取积分平方误差可和。确实，固定 $l$ 后按 [图收敛](../cocycle.md) 逐 $s$ 逼近，再用支配收敛和对角选取即可。以下只用几乎每个固定 $s$ 的收敛。

省略下标，记 $U,V$ 为 [有限矩阵余循环](../cocycle.md#有限矩阵) 的两酉。对几乎每个 $s$，$(U-V)\Omega\to0$，从 $P$ 的循环性得 $(U-V)\xi\to0$。置
$$
 x=\sigma_{11}^s(a_l)\Omega,\quad y=\sigma_{01}^s(a_l)\Omega .
$$
由 (2) 及前段逼近，有 $\|x-\xi\|+\|y-\xi\|\le C|s|+o_l(1)$，$C$ 与 $s$ 无关。展开
$\langle Ux,Vy\rangle-\langle x,y\rangle$。含零次或一次误差向量的项趋于零，其中
$$
 \langle U\xi,V(y-\xi)\rangle-\langle \xi,y-\xi\rangle
                       =\langle(U-V)\xi,V(y-\xi)\rangle .
$$
二次误差项为 $O(s^2)+o_l(1)$。另一方向按 [余循环证明](../cocycle.md) 的有限矩阵恒等式，有
$$
       \langle Ux,Vy\rangle=
       \langle\sigma_{10}^s(a_l)\Omega,\sigma_{00}^s(a_l)\Omega\rangle
                       +o_l(1).
$$
这一步用 $(U-V)\Omega\to0$ 和 $\|a_l\|$ 一致有界。于是两边的矩阵模向量都换成 $\Delta_{ij,l}^{is}\xi$ 后，两个内积的差是 $O(s^2)+o_l(1)$。按谱定理，
$$
 \langle\xi,\Delta_{ij,l}^{is}\xi\rangle
 =\|\xi\|^2-2\pi i s\langle\xi,K_{ij,l}\xi\rangle+O(s^2)
$$
余项由 (2) 一致控制。各交叉内积的一次项因此给 (3) 左侧乘 $\pm 2\pi i s$。先送 $l\to\infty$ 再沿好点 $s\to0$，即得 (3)。

同一证明可允许 $a=a_l$ 随 $l$ 变，只要 $\sup_l\|a_l\|<\infty$ 且 $a_l\Omega$ 在真空空间中有紧闭包。也可以允许 $P$ 随 $l$ 松动，只需对每个 $\epsilon>0$ 能以 $\|p_l\|$ 一致有界的 $p_l\in M_{11,l}'$ 达到 $\|\xi-p_l\Omega\|\le\epsilon$。
