# 有限角列的一个矩阵 Laurent 多项式

ising-max-10，Lacia。采用[共同磁列 (1)–(4)](column.md)及[饱和谱数 (1)–(2)](row.md)的候选前提，$n<\infty$。内点微分式和无混合已给出时，下面的计算本身不要求剩余谱恰有 $n$ 个点。沿用 $V,\mathcal R,W,H,p,P_0(z)=z^2 I+2zC_0+A_0$。使用实正交基，$C_0^T=-C_0$，$A_0^T=A_0$。$B(z)=z^2+\nu^2$，$\delta=1-\nu$。

## 计数

可由有限矩阵 $A_0,C_0$ 构造一个实对称矩阵 $L$。存在由磁列确定的非零实向量 $v\in V$，使
$$
 \begin{aligned}
       D(x)&=x+x^{-1}-2\cos(\pi\delta),\\
       Q(x)&=x e^{\pi C_0}+L+x^{-1}e^{-\pi C_0},\qquad x>0,\\
       \boxed{\quad Q(x)\ \ge\ D(x) vv^* ,\qquad
               v^*Q(x)^{-1}v=1/D(x).\quad}                         \tag{1}
 \end{aligned}
$$
逆只在可逆处使用，至多删去有限点。令
$$
       k=\dim\operatorname{span}\{Q(x)^{-1}v:x>0,\ \det Q(x)\ne0\}.
$$
则完整预解的非对角块满足
$$
    \boxed{\qquad
        \operatorname{rank} W^*(H+s)^{-1}(I-WW^*)\le n-k
                            \qquad(s>0).
          \qquad}                                                  \tag{2}
$$
$k$ 也等于向量 Laurent 多项式 $\operatorname{adj}(Q(x))v$ 的系数秩，且 $k=1$ 只能在 $n=1$。这给[两维预解稿](endpoint.md)另一种证明。$k=n$ 足以使 $\mathcal R$ 约化 $H$，没有反称 $k<n$ 时必漏出。

## 向上递推的极限

置
$$
 T(z)=P_0(z+i)/B(z+i),\quad l=-iz,\quad
 \Psi(z)=\lim_{N\to\infty}
       (l+2N)^{iC_0} T(z+2(N-1)i)\cdots T(z+2i)T(z).
$$
取右半平面对数。则 $\Psi$ 在闭上半平面解析有界，
$$
          \Psi(z)=\Psi(z+2i)T(z),\qquad
          \Psi(z)=(-iz)^{iC_0}+O(1/|z|)\quad(|z|\to\infty).          \tag{3}
$$
对 $|l|\ge1$，$(l+2)^{iC_0}T(z)l^{-iC_0}=I+O(|l|^{-2})$，由 $2C_0/(z+i)$ 与矩阵幂一次项抵消，两端幂的范数由 $\arg l$ 一致控制。右半平面上 $\sum_{j\ge0}|l+2j|^{-2}\le C/|l|$。这给大端展开、极限及在大端的可逆性，小段用递推的有限乘积。按同一公式延到下半平面，唯一可能极点为
$$
               -i(\delta+2j),\quad -i(2-\delta+2j),
                         \qquad j=0,1,\ldots ,
$$
均至多一阶。特别 $\Psi(-\bar z)=\overline{\Psi(z)}$。对任一上半平面有界解析解 $b(z+2i)=T(z)b(z)$，$\Psi(z)b(z)$ 是有界虚周期函数，故为常列。取 $b=m$ 得 $v$，由实性和大端可逆性知实且非零。

## 两条极点列

定义 $G(z)=\Psi(z)\Psi(-z)^T$。因 $T(-z-2i)^T=T(z)$，它为 $2i$ 周期亚纯矩阵，可能极点在模 $2i$ 的 $\pm i\delta$ 且至多一阶。故 $D(e^{\pi z})G(z)$ 整且周期。由 (3)，当 $\Re z\to\pm\infty$ 时 $G(z)\to e^{\pm\pi C_0}$，在任一固定闭水平带上一致。用 (3) 时略低于实轴的有界高度可先递推到上半平面，有限次 $T$ 趋恒等。换 $x=e^{\pi z}$，所得函数在零和无穷至多一阶极点，必为 (1) 的 $Q(x)$。$G(-z)=G(z)^T$ 且实轴 Hermitian，故 $L$ 实对称。

实轴 $v=\Psi(t)m(t)$，$\|m(t)\|=1$。故 $G(t)\ge vv^*$，并在可逆处有 $v^*G(t)^{-1}v=1$，得 (1)。特别 $v^* e^{\pm\pi C_0} v=1$。若 $k=1$，则两端的 $e^{\pm\pi C_0}v$ 共线，必相同，故 $C_0v=0,\|v\|=1$。由 (3) 与[长度核 (1)](../../20261211-ising-c4-02-entropy/loss/kernel.md)，
$$
         \|v\|^2=\lim_{N\to\infty}\|m(iN)\|^2
                          =\int e^{-\pi a}d\rho(a).
$$
详细平衡及取等迫使 $\rho$ 集中零，故 $K_*=0$ 而 $n=1$。

## 非对角预解的秩

由几何伸缩只验 $s=1$。对任一 $y\perp\mathcal R$，按[预解稿 (2)–(3)](endpoint.md)将 $\phi=W^*(H+1)^{-1}y$ 的 Fourier 变换除去标量预解的 Mellin 因子，得有界解析列 $b$ 满足 $b(z+2i)=T(z)b(z)$，实轴 $m(t)^*b(t)=0$。该稿至行列式前的论证只用有限矩阵的 Hermitian 性，不限二维。$v'=\Psi b$ 为常列，于是
$$
                v^* Q(e^{\pi t})^{-1} v'=0 .
$$
故 $v'$ 位于至多 $n-k$ 维的固定空间。$\phi\mapsto v'$ 是线性单射，得 (2)。

若仍取[谱数 (1)](row.md)，还有 $C_0$ 谱简单且 $v$ 为循环向量。确实由 (3)，任意有限组 $m(iN e^{s_j})$ 的极限 Gram 核为向量 $e^{-is_j C_0}v$ 的 Gram 核，按该稿第一节可以取满秩。这并未迫使 $\{Q(x)^{-1}v\}$ 也满秩。
