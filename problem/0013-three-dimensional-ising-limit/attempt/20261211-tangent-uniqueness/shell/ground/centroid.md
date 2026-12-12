# 全一磁系数迫使质心窄窗超过临界量级

Lacia，t16v。固定题定三维最近邻临界自由态，采用 07 [全部正虚度比 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/pole/sector.md)、02 [逐尺度系数 (1)–(2)](../../../20261211-ising-c4-02-entropy/front/coefficient.md)、t16w [磁质量](../../../20261211-conformal-locality/light/scalar.md) 及其候选前提。下文读出一项与**输出质量测试**有关的必要条件。先不要求位置概率无原子、真长度等号或磁权概率。末节另用 t16w [质心远端 (1)](../../../20261211-conformal-locality/marginal/central.md)。

## 压到一种固定的横向读数

$X$ 在非空、紧、双向伸缩不变的实际切线集合 $\mathcal K$ 中变化。采用 $K_X(1)=1$，
$$
       h_X(L)=\sqrt{K_X(1/L)/L},\quad
       \delta_-=\alpha-1/2,\qquad
       \delta_+=\beta-1/2,\qquad 0<\delta_-\le\delta_+<1/4 .
$$
$\Phi_X=J_X 1$ 是单磁点泛函，$m,M$ 分别是磁输入和内部输出质量。真位置均指扣除质心后的位置，$A_q=\mu(\cos(qx))$。置
$$
      V_R=J_X[(1+m^2/R^2)^{-1}],\qquad
      \psi(x)=\int_{1}^{2}\chi(t)\cos(tx)\,dt,\qquad
             \chi\in C_c^\infty(1,2),\quad\int\chi=1 .
$$
取实 $\chi$，可不要求非负。设对每个 $X\in\mathcal K$，02 的余弦系数满足
$$
                         c_j(X)=1\qquad(j\ge1).                    \tag{H}
$$
等价地，07 的余弦系数为 $a_X(d)=1/d$ 于全实 $d>0$。确实 $d=1$ 附近的 Taylor 系数是 $(-1)^{j-1}c_j$，由 (2) 在小复圆盘的一致界及 Cauchy 公式得到，再在连通扇区用恒等定理。

给定任意 $s>\delta_+$，$0<c_0<C_0$。允许在每个 $X$ 上取随 $Q$ 变化的任意内部测试 $\xi$，满足
$$
             \|(1+M)^s\xi\|\le C_0,\qquad
               |\langle \xi,\Phi_X\rangle|\ge c_0 .
$$
第二式按负图读。则
$$
     \boxed{\qquad
       \lim_{Q\to\infty}\,
         \inf_{X,\xi} h_X(Q)\|\mu(\psi(Qx))\xi\|
                          =+\infty .
       \qquad}                                                       \tag{1}
$$
特别可对 $X$ 变化的任意一列取下限。不要求 $\xi$ 在单磁空间。可取 $V_1$ 或任意固定正阶 $(1+m^2)^{-j}$ 的磁波，选 $s$ 略大于 $\delta_+$ 即可，接触下界由单磁质量累计的单位带下界给出。

**证明。** 先固定任意 $0<r<1$。对 $1\le t\le2$ 取载频 $tQ$ 和比值 $d=(r/t)^2$，故 $A_{tQ}V_{rQ}$ 正是 07 的波乘 $d$。由 (H)，有
$$
   \sup_{X,\,1\le t\le2}
       \|(1+M)^{-s}(A_{tQ}V_{rQ}-\Phi_X)\|
                                 \le C_{s,r}Q^{-\epsilon},          \tag{2}
$$
其中 $\epsilon>0$ 可小于 07 的实轴余幂及 $s-\delta_+$。具体地，单位带用原估计，$1\le L\le tQ$ 的二幂带付 $C_r L^{\delta_+-s}(L/Q)^\epsilon$。更高端对 $\Phi_X$ 求几何和，对另一项用 $\|V_{rQ}\|\le C h_X(rQ)$。由此 $\epsilon$ 可取共同小值，**没有要求** $C_{s,r}$ 在 $r\downarrow0$ 一致。

将 (2) 乘 $\chi(t)$ 积分，$V_{rQ}$ 与 $t$ 无关。Cauchy 给
$$
  c_0-O_{s,r,\chi}(Q^{-\epsilon})
     \le|\langle\mu(\psi(Qx))\xi,V_{rQ}\rangle|
     \le C r^{\delta_-} h_X(Q)\|\mu(\psi(Qx))\xi\|.
$$
末项只用全尺度滑动下幂。先让 $Q\to\infty$，再取 $r$ 任意小，得 (1)。若只知 $d\ge1$，不能在同一固定 $\chi$ 上这样缩短磁质量窗。

## 可直接反测的量

记 $P(t)=\mu(\mathbf1_{|x|\le t})$。任取 $k>0$，(1) 给
$$
 \lim_{Q\to\infty}\inf_{X,\xi}
       h_X(Q)^2
       \big\langle \xi,\mu((1+Q|x|)^{-k})^2\xi\big\rangle=+\infty .
                                                                    \tag{3}
$$
因为 $|\psi(u)|\le C_k(1+|u|)^{-k}$，且是在交换位置谱上比较。此处平方是从**同一份条件概率**独立抽取两枚位置，不能用两个不同的向量态代替。特别是对某个固定 $X$ 和合格的固定 $\xi$，
$$
      \sup_{Q\ge1} h_X(Q)^2\langle \xi,P(1/Q)^2\xi\rangle<\infty
                                                                    \tag{4}
$$
即排除 (H)。确实将 (3) 按 $Q|x|\le1$ 和 $2^l\le Q|x|\le2^{l+1}$ 分片，使用 (4) 的范数上盖及 $h_X(Q)/h_X(Q/2^{l+1})\le C2^{(l+1)\delta_+}$，取 $k>\delta_+$ 即可。反向不能从一次光滑读数的发散直接断言锐窗在每一尺度都超界。允许 $\xi$ 有正负号及复杂的磁外分量，需保留其非零接触。

## 大贡献来自整份位置概率的收缩

现在取 $\xi=J_X[(1+m^2)^{-j}]$，$j$ 固定正整数，以 $\mathbb E_\xi$ 表其位置谱积分，置
$$
                   B=\mu(\min(1,x^2)).
$$
给定 $a>0,\ 0<\sigma<1$，满足 $2a+\sigma<1-2\delta_+$。则在 (H) 下
$$
 \boxed{\qquad
  \lim_{Q\to\infty}\inf_{X\in\mathcal K}
   h_X(Q)^2\,\mathbb E_\xi
          \left[\mathbf1_{\{B\le Q^{-a}\}} P(Q^{-1+\sigma})^2\right]
                          =+\infty .
       \qquad}                                                       \tag{5}
$$
确实由快降，在 (1) 的平方里可把 $\mu(\psi(Qx))$ 限在 $|x|\le Q^{-1+\sigma}$，误差按任意逆幂。取 $0<\lambda<1$ 足够近一，t16w 的质心远端式给
$$
 \begin{aligned}
 h_X(Q)^2\mathbb E_\xi[
    \mathbf1_{\{B>Q^{-a}\}}P(Q^{-1+\sigma})^2]
 &\le C Q^{2\delta_++2a}
                  \mathbb E_\xi[B^2 P(Q^{-1+\sigma})]\\
 &\le C_\lambda Q^{2\delta_++2a-\lambda(1-\sigma)}=o(1).
 \end{aligned}
$$
由 $|\psi|\le\|\chi\|_1$ 得 (5)。在保留的事件上，对 $0<b<a/2$，
$\mu(|x|>Q^{-b})\le Q^{2b-a}$。所以与 (5) 冲突所需的上盖只须检查这些几乎全部位置都靠近质心的样本。$B$ 是截断的二阶矩，不能由此推出真长度的同样逆幂。

**仍缺。** (1)–(5) 都在全一假设下成立。仅有某个正幂的裸收缩仍不足以排除 (5)。反之，若找到了用于 (4) 的一枚测试，首先排除的是该不变集上所有系数恒一。要推出完整 C，还须排除非零系数缺口与非零内段压力共存的可能，参看 06 [同号近重合 (1)–(3)](../../../20261211-c4-06-exterior-response/invariant/annulus.md)。
