# 整个低谱带上带符号二次超荷的压缩

本节改进[窄窗间隙](gap.md)。用[球内分解](inner.md) 与[球外线性转移](outer.md)，把相对窗宽的逐秩损失消去。结论对整个低能谱带成立，含零模。不需要对固定秩的散射谱或零模作分类。

## 结论

有绝对常数 $A>1$，对所有 $N\ge2$、$0<\eta\le1/4$、$\Pi_q=\mathbf1_{[0,q^2]}(h_N)$，
\[
 \boxed{\quad
 0<q\le (2/\eta)^{-A^N}
 \quad\Longrightarrow\quad
 \|\Pi_q\mathfrak m_\alpha\Pi_q\|\le\eta q,\qquad
 \|\Pi_q\mathfrak c_N\Pi_q\|\le\eta q^2.
 \quad} \tag{1}
\]
对任意实单位超荷成立。特别地，有另一绝对常数 $C>1$ 使得
\[
 \boxed{\quad
  \sigma_{\rm p}(h_N)\cap (0,\exp(-C^N)]=\varnothing .
 \quad} \tag{2}
\]
从而若有趋零的正点能量 $E_N$，则 $N\ge c\log\log(1/E_N)$。与[较早的间隙](gap.md) 比较，双对数中的秩从二次变为一次。对 $\eta$ 解不等式还给出固定秩时一个正幂的改进，见末节。

## 分区与一次真分拆

选径向实乘子 $\chi_i,\chi_o$，平方和为一，分别支撑在 $r\le2H/q$ 及 $r\ge H/q$，梯度至多 $Cq/H$。$H\ge (C N)^C$。对带符号形式有严格等式
\[
 \mathfrak m_\alpha[f,g]=\mathfrak m_\alpha[\chi_i f,\chi_i g]
                      +\mathfrak m_\alpha[\chi_o f,\chi_o g] . \tag{3}
\]
先在物理核心上使用乘子性质，再由[形式界](spin.md#直接恒等式) 及超荷乘积公式逼近。此处未把 $M_\alpha f$ 当成有界范数的向量。

取 $\epsilon\le c\eta/N^2$、$H\ge (C N/\eta)^C$，可取 $\epsilon=c\eta/N^2,\ H=(C N/\eta)^C$。由[球内 (2)](inner.md#结论)（还原能量单位）和[球外 (1)](outer.md#命题)，只要
\[
 0<q\le(2/\eta)^{-A_0^N} \tag{4}
\]
且 $A_0$ 是充分大的绝对常数，就有两个压缩映射 $G_i,G_o$，值于各自真分拆产品直和上的低谱带 $[0,4q^2]$，使 $\Pi_q$ 中任意单位列 $f,g$ 满足
\[
 \big|\mathfrak m_\alpha[f,g]-
       \sum_{\ell=i,o}\mathfrak m_\alpha^{s,\ell}[G_\ell f,G_\ell g]\big|
             \le\eta q/2 . \tag{5}
\]
(4) 使用 $\log(CN/\eta)\le C^N\log(2/\eta)$ 吸收固定多项式及常数。内区单组由[统一 Hardy 界](singlet.md) 控制了带超荷的一侧。外区非对易背景只在选定超荷上取精确快线。两侧均在真分拆上用谱投影得到同一个输出能量上界。至此还没有使用任何低秩假设。

## 子秩归纳

在任一个产品上 $\mathfrak m_\alpha^s$ 是各内部块的 $\mathfrak m_{j,\alpha}$ 带旁观宇称因子的和，自由中心没有二次项。总低谱带 $[0,4q^2]$ 是每一块同一低谱带的子空间。若所有 $m<N$ 的 (1) 都适用于参数
\[
 q'=2q,\qquad \eta'=\eta/(8N),
\]
则该产品上二次项压缩的范数至多 $2N\eta' q=\eta q/4$，因每个旁观宇称均为酉且保持能量。按直和仍有此界。代入 (5) 即得 (1) 第一式，秩一的二次项为零。

为核对递推，沿严格降秩链每一步 $q$ 翻倍，误差参数除以至多 $8N$。全链上只需满足
\[
 2^N q\le \big(2(8N)^N/\eta\big)^{-A_0^N}.
\]
选 $A$ 充分大，所需条件由 (1) 的左端保证，因为 $N\log(8N)\le C_1^N$。没有再将每一层的 $A_0^n$ 相乘。第二式由 $\mathfrak c_N=\{Q_\alpha,\mathfrak m_\alpha\}/2$ 的窗上形式和 $\|Q_\alpha\Pi_q\|\le q$ 得出。

若 $q^2$ 为实际正原子，则其上 $\mathfrak c_N=q^2/3$，由[弱维里公式](shear.md#本征空间上的弱维里式) 得到。取 $\eta=1/4$ 得 (2)。

## 速率与限制

若 $0<q\le8^{-A^N}$，取 $\eta=2q^{1/A^N}$，则
\[
 \|\Pi_q\mathfrak m_\alpha\Pi_q\|\le2 q^{1+1/A^N}.
\]
这给出带符号二次超荷项的算符范数衰减，而非绝对值乘子的界。由 (1)，对 $h_N$ 的 $[0,q^2]$ 谱带中能量期望至少为 $\theta q^2$ 的单位向量，普通膨胀交换子 $2h_N-6\mathfrak c_N$ 至少为 $(2\theta-6\eta)q^2$。当 $\theta$ 很小时此式不能给出正号。原题还需达到 $q$ 为 $N^{-1/2}$ 常数倍的范围，(1) 的起始尺度不足。
