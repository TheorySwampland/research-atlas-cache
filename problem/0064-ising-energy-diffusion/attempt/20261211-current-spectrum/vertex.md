# 与选取锚点无关的慢源

2026-12-12 UTC。结合 [逐层对偶](weight.md) 与 [局域谱下界](curvature.md) 得到的纸面推论。这里“局域”指有限跨度，$Q$ 为零动量的能量正交投影。

## 恒等式

在左锚表示中取一族酉算子 $U(k)$，$U(0)=I$。假设它保留各 Pauli 权重，对每个有限字在零点可微，导数将有限字送到有限线性组合。只需在固定权重上微分局域输入，那里 $L_k$ 一致有界。记 $\widehat L_k=U(k)L_kU(k)^\dagger$，$V=\partial_k\widehat L_k|_0$。由跨度或端点位置产生的对角相位均允许。

取局域偶 $Y$ 源 $f$，权重不超过 $N$。由 [式 (7)](weight.md#局域对偶)，存在一个与 $U$ 无关的局域奇 $Y$ 向量 $w_f$，权重至多 $N+1$，使
$$
\delta w_f=(T^{-1}-1)f+G,\qquad P_{\le N}G=0 .
$$
把 $w_f$ 和 $f$ 也表示为零动量像。连续性及微分给出
$$
\langle j,w_f\rangle_0=\langle q,f\rangle_0,\qquad
\Gamma_n(Q V w_f)=-\Gamma_n(Q f)\quad(2n\le N).
\tag{1}
$$
这里 $q=ZZ+gX+hZ$，$\Gamma_n$ 对测试量共轭线性。第一式先在非零动量将 $\langle e,\delta w_f\rangle_k$ 的两种表达式相等，约去 $e^{-ik}-1$ 后令 $k\to0$。为证第二式，对
$$
i\widehat L_k U(k) w_f(k)=(e^{-ik}-1) U(k) f(k)+U(k)G(k)
$$
微分，再除以 $i$。高权重项的导数被 $\Gamma_n$ 和能量配对同时消去。余项 $L_0 (Uw_f)'(0)$ 是有限跨度的生成元像，与能量正交，且被每个 Gibbs 系数消去。投影后即得 (1)。压缩 $\widehat Q_k\widehat L_k\widehat Q_k$ 在零点的导数若再左乘 $Q$，作用于 $w_f$ 给出同一个 $Q V w_f$。这是因 $w_f\perp q$，$\widehat Q'_0$ 只在能量与其正交空间之间有块，且 $L_0 q=0$。

## 结论

取 $N\ge4$、$f=e_0+X_0 X_1$。则
$$
\langle j,w_f\rangle_0=\chi,\qquad \Gamma_2(Q V w_f)=-g^2 .
$$
若不变流投影为零，则对每个上述的 $U$，固定局域源 $Q V w_f$ 的零动量 Abel 响应趋于无穷。此处 $e_0+X_0X_1$ 关于键中心反射对称，故 $w_f$ 可取关于格点零反射奇。也可只取 $f=X_0X_1$，在保持相同二阶系数的同时令 $w_f\perp j$。

更一般地，取 $N\ge2m$，用 $f_r=X_0\cdots X_{r-1}$，$2\le r\le m$。按 $n=2,\ldots,m$ 的行和 $r=2,\ldots,m$ 的列，(1) 给出下三角矩阵，对角为 $-g^r$。因为 $\Gamma_n(f_r)=0$ 对 $n<r$ 成立且 $\Gamma_r(f_r)=g^r$。由 [曲率稿](curvature.md) 的二、三阶原像排除，取 $m=3$ 给出两个在代数商 $\mathcal H_0/\operatorname{ran} L_0$ 中线性独立的局域顶点源。若另有 $m_j(\eta)=O(1)$，取 $m=4$ 给出三个。商中不取像的闭包。

故若一条路线既要求无不变流，又要求在上面所有局域输入的一阶动量顶点方向都有界的零频响应，则这样的要求无法同时成立。结论没有把这些固定输入替换为随频率变化的真实投影电流响应向量，也没有证明所研究的标量记忆函数发散。
