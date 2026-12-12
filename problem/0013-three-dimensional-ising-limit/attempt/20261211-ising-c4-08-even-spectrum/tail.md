# 一维横截面上的单一余项

本页是独立的 Hilbert 空间引理。与 [概率平均](average.md) 配合时所需的物理谱投影条件 (1) 另行证明。出发点是 [OpenAI 四维稿第 4 节的 Exact tail 引理](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/04-dispersion.tex#L474-L540)。本页用三维的余弦变换，直接对投影计算，不需要预先作重数空间的平凡化。另给正交性带来的严格常数及临界矩。

## 假设

令 $J_\ell,J_t:L^2(\mathbb R_+,dM)\to\mathcal K$ 是正交的两份带常数嵌入，
$$
           J_\ell^*J_\ell=A I,\qquad
           J_t^*J_t=D I,\qquad J_t^*J_\ell=0 .
$$
取 $A\ge0,\ D>0$，写 $J_c=J_t+J_\ell/2$。设 $\Lambda\ge0$ 自伴，$P_R=\mathbf1_{(R,\infty)}(\Lambda)$。定义三个从长度到质量的积分变换，前系数均为 $\sqrt{2/\pi}$，核分别是
$$
  C(M,r)=\cos(Mr),\qquad
  S(M,r)=\sin(Mr),\qquad
  H(M,r)=\frac{\sin(Mr)}{Mr}-\cos(Mr).
$$
算子记为 $\mathcal C,\mathcal S,\mathcal H$。以下有界支撑指本质支撑。

只要求每个 $R>0$，对支在 $[0,R]$ 的每个 $F\in L^2(dr)$，
$$
                P_R J_c\mathcal C F=0,\qquad
                P_R J_\ell\mathcal H F=0 .                         \tag{1}
$$
设有一族酉 $U_a$，$a>0$，令 $f_a(M)=\sqrt a f(aM)$，满足
$$
          U_a J_j f=J_j f_a\quad (j=\ell,t),\qquad
          P_{aR}U_a=U_aP_R .                                       \tag{2}
$$

## 投影及临界一阶矩

存在 $q\ge0$，对上述 $F$ 有
$$
 \boxed{\begin{aligned}
   P_RJ_\ell\mathcal C F&=-2P_RJ_t\mathcal C F,\\
   \|P_RJ_\ell\mathcal C F\|^2
     &=\frac qR\left|\int_0^R F(r)\,dr\right|^2,\qquad
        0\le q\le\frac{4AD}{A+4D}.
 \end{aligned}}                                                     \tag{3}
$$
特别地，对任意一枚积分不为零且有界支撑的 $F$，写 $v=J_\ell\mathcal C F$，则
$$
  \langle v,\min(\Lambda,L)v\rangle
             =q\left|\int F\right|^2\log L+O_F(1)
                                \qquad (L\to\infty).               \tag{4}
$$
截断二阶矩 $\langle v,\min(\Lambda,L)^2v\rangle$ 的主项是 $2q|\int F|^2 L$。故只需一枚这样的 $F$ 有 $o(\log L)$ 的截断一阶矩，就能把 (1) 中 $\ell$ 的 $\mathcal H$ 全面换成 $\mathcal C$。

## 证明

$\mathcal C$ 和 $\mathcal S$ 是 Fourier 变换的偶、奇部分，均为酉且自逆。令 $(Pg)(r)=r^{-1}\int_0^r g(z)dz$。在 $r=e^x$ 下乘 $e^{x/2}$ 到 $L^2(dx)$，$P$ 是与 $\mathbf1_{x>0}e^{-x/2}$ 的卷积。因 $(1/2+i\xi)^{-1}-1$ 的模为一，$P-I$ 为酉。对紧支光滑函数直接积分 $\cos(Mz)$ 给
$$
                    \mathcal H=(P-I)\mathcal C,\qquad
                    \mathcal H\mathcal C=P-I.                       \tag{5}
$$
第一式把长度、质量的正半轴临时识别。故 $\mathcal H$ 是酉，核对称使其自伴。若 $\int F=0$ 且支在 $[0,R]$，则 $(P-I)F$ 仍支在此处，(1)、(5) 给 $P_R J_\ell\mathcal C F=0$。因此存在唯一向量 $d_R$ 使
$$
               P_R J_\ell\mathcal C F=d_R\int F.
$$
可取 $F=\mathbf1_{[0,R]}/R$。第一行 (3) 由 (1) 立即得出。另有 $P_{R'}d_R=d_{R'}$ 于 $R'>R$。将 $F$ 换成 $a^{-1/2}F(\cdot/a)$，其余弦变换正是 $(\mathcal C F)_a$，而积分乘 $\sqrt a$。故 $\sqrt a d_{aR}=U_a d_R$，从而 $\|d_R\|^2=q/R$，$q=\|d_1\|^2$。

对每个实数 $s$，在估计投影范数前从 $J_\ell$ 减去 $sJ_c$。投影不变，故
$$
   \frac qR\le \frac1R\left(A(1-s/2)^2+Ds^2\right).
$$
取 $s=2A/(A+4D)$ 即得 (3) 的上盖。最后用谱积分的逐层公式 $\min(\lambda,L)=\int_0^L\mathbf1_{\lambda>r}dr$，在超过支撑半径后全部用 (3)。截断平方的权改为 $2r$ 即可。

## 尚缺输入

若 $q=0$，(1) 提高到了余弦支撑。若 $A=0$，按 [平均判据](average.md) 支撑中的切线各有尺度律。二者的逆向联系必须另证。特别是 $q=0$ 本身还没有把 $\ell$ 变成局部算子。若 $q>0$，(4) 指出了三维的对数阶。四维对应的是二阶矩，不能照搬其配平。这里完全没有引入局部的 virial current。
