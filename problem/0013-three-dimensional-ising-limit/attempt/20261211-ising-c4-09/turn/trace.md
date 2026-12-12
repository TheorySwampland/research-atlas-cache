# 局部余量下整组近顶根的法向总量

ising-max-09 子任务，Lacia。候选。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意实际磁切线 $Z$ 的正倍数。只对这一场作试验。采用 01 的[二窗表示 (1)][matrix]（`8c96905c`，有限块表示有端内复核）、[局部 (6)][local]和[多片 (3)–(5)][patch]（均 `d1ba848f`）、[跨壳 (1)][decay]（`be4ad611`）及[选壁 (4)][wall]（`d1ba848f`）与各自上游输入。此处把局部只容一维运动的证明用在**整组根的法向迹**，不需要在多片间选取共同的矩阵。应用见[近顶计数](number.md)。

## 测度与两个估计

$v$ 为非负非零有界紧支体窗。令 $M(v)=E\exp(iZ(v))$，正 Lee–Yang 倒根按非增排为 $\lambda_j(v)$，$F=\lambda_1$，$G$ 为零场二点型，$m_h(B)=-D_h\log M(B)$，$K_B(h,k)=-D_hD_k\log M(B)$。后两者只在本段所用的首根前读。以 $Q_r(x)$ 表最大范数半宽 $r$ 的闭盒。给 $f$ 满足 $F(f)\le1$，$0<\delta<1/4$，置
$$
 \mu=\mu_{f,\delta}=\sum_{\lambda_j(f)\ge1-\delta}\alpha_j,
          \qquad \alpha_j(E)=D_{f\mathbf1_E}\log\lambda_j(f).
                                                                    \tag{1}
$$
每项是相对于 $f\,dx$ 绝对连续的概率，根数有限，由[有界密度的单根性][simple]（`8c96905c`）、单调性与齐次性，亦见 [01 分区法向][pick]（`be4ad611`）。$\mu$ 的总量恰为所数的根数，允许随窗变化而无上盖。以下结论对给定固定参数一致。

**一份有余量的子窗。** 给 $0<\kappa<1$，$F(B)\le1-\kappa$，$u=f\mathbf1_E\le B\le f$。则
$$
        \boxed{\quad
     \mu(E)\le C_\kappa\left[
       K_B(u,f-B)+\sqrt\delta\,G(u,B-u)\right]
                            \quad (\delta\text{ 充分小}).
             \quad}                                                \tag{2}
$$
若 $u,f-B$ 分隔在半径 $a,b$ 同心盒的内外两侧，$b\ge8a$，则第一项最多 $C_\kappa(a/b)^\theta$，$\theta=\theta(\kappa)>0$。也可交换内外，或把 $f-B$ 划成多片分别相加。这来自[跨壳 (1)][decay]及所有子窗的 $F\le1$。

**固定几何内的总量。** 给 $0<r<1$，$R>0$ 和任意可测 $E\subset Q_R(o)$。若
$$
      F(f\mathbf1_{Q_{rR}(x)})\le1-\kappa\qquad(x\in E),
$$
便有
$$
       \boxed{\quad \mu(E)\le 1+o_{\delta\downarrow0}(1).
                 \quad}                                           \tag{3}
$$
误差只依赖 $\kappa,r$ 及模型常数，没有除以 $\mu(\mathbb R^3)$。局部假设不要求整窗或 $f\mathbf1_E$ 的首根有余量。

## Schur 补的迹

令 $t=1-s$，$0<s<1/2$。以 $u=f\mathbf1_E,f-u$ 在[二窗表示 (1)][matrix]取
$$
    T=\begin{pmatrix}D&Q\\Q^*&L\end{pmatrix},
            \quad P=\operatorname{diag}(I,0),\quad
            \|T\|=F(f),\quad\|D\|=F(u).
$$
如原稿将变量同时乘上同一个实数就得到各自正、负倒根谱。$e_j$ 为 $T$ 在 $\lambda_j=\lambda_j(f)$ 的单位向量，有 $\alpha_j(E)=\|Pe_j\|^2$，对 $(I+zP)^{1/2}T(I+zP)^{1/2}$ 的单根分支求导即可。令 $R=(I-tT)^{-1}$。正则化行列式求导再用 Schur 补，得到
$$
 \begin{aligned}
   m_u(tf)-m_u(tu)
     &=\operatorname{Tr}\big[(T R)_{11}-D(I-tD)^{-1}\big]\\
     &=t\operatorname{Tr}\big[(I-tD)^{-1}Q R_{22}Q^*(I-tD)^{-1}\big].
 \end{aligned}                                                      \tag{4}
$$
这里两份一次正则项 $D$ 在差中相消。最后是正迹类算子，因 $Q$ 为 Hilbert–Schmidt。只在 $R_{22}$ 的正分解中保留 (1) 所选各向量，写 $a_j=Pe_j$，有 $Q(e_j)_2=(\lambda_j-D)a_j$。所以
$$
   s[m_u(tf)-m_u(tu)]
       \ge \sum_{\lambda_j\ge1-\delta}
               \frac{ts}{1-t\lambda_j}
              \|(I-tD)^{-1}(\lambda_j-D)a_j\|^2 .
$$
当 $F(u)\le1-\kappa$ 时，$(\lambda_j-x)/(1-tx)$ 在 $|x|\le 1-\kappa$ 上至少是 $1-(s+\delta)/\kappa$。因此 $s+\delta<\kappa$ 时
$$
    \boxed{\quad
     \frac{ts}{s+\delta}\left(1-\frac{s+\delta}{\kappa}\right)^2
                 \mu(E)\le s[m_u(tf)-m_u(tu)] .
            \quad}                                                \tag{5}
$$
关键是误差乘所选位置的总权，即使一个大谱簇在这片上每个向量的投影都很小，也不按根的枚数另付误差。

由 [01 局部 (6)][local]，
$$
      m_u(tf)-m_u(t B)\le (t/s)K_B(u,f-B).
$$
再在整窗 $B/(1-\kappa/2)$、内窗 $u/(1-\kappa/2)$ 上用同式，参数换成 $t(1-\kappa/2)$。[同稿 (6) 后][local]的单腿正分式给 $K_{u/(1-\kappa/2)}(u,B-u)\le C_\kappa G(u,B-u)$，所以
$$
           m_u(tB)-m_u(tu)\le C_\kappa G(u,B-u).
$$
令 $s=\sqrt\delta$，即得 (2)。

## 多片时把总量限制为一

共同平移、伸缩及场与窗取相反单位，使 $R=1,o=0,g(1)=1$。若 (3) 失败，取 $\delta_i\downarrow0$ 的违例列。先以固定细网格覆盖单位盒，抽子列使碰到各个 $E_i$ 的网格集合不变。把 $K$ 取为这些网格闭包之并，网格充分细则对 $K$ 中每个点的 $r/2$ 盒仍有同一首根余量。这样满足 [01 多片 (1)][patch]。

沿用该稿在更细网格上选出的有限多个小块 $u_{a,i}=f_i\mathbf1_{V_a}$ 的覆盖，半开划分、允许再取子列。每块有 $F(u_{a,i})\le1-\kappa$，它们之并覆盖 $K$。该稿 (4) 在 $m=1$ 处及 (5) 末段 $q\le1$ 合起来正是
$$
     \lim_{t\uparrow1}\lim_i(1-t)
       \sum_a[m_{u_{a,i}}(tf_i)-m_{u_{a,i}}(t u_{a,i})]
                                    =q\le1 .                      \tag{6}
$$
这里只引用稿内的迹结论，单凭“第二根上移为小量”不足以给 (6)。对每块单独使用 (5)，相加，先固定 $s$ 送 $i\to\infty$，再让 $s\downarrow0$，左侧系数趋一。由 (6) 得 (3)。不需要多于两个窗的共同 Helton–Vinnikov 表示。

## 穿过一张圆壳的代价

下稿取 $u$ 为 $B$ 在一个球内、球外、或两枚同心球之间的限制。若割球半径可在指定的 $[r,2r]$ 中选取，则能令每张切面的 $G(u,B-u)$ 费用至多一个模型常数。事实上平均切面分开的二点质量，正好是[选壁 (4) 后][wall]的结论。多张切面可每张在整份 $f$ 上先选，代价按张数相加。这里使用的是 $F(f)\le1$ 给出的球质量界和滑动上幂小于一，不是 $G(f,f)$ 的统一上盖。

[matrix]: ../../20261211-c4-01-dilation-order/audit/block.md
[local]: ../../20261211-c4-01-dilation-order/terminal/local.md
[patch]: ../../20261211-c4-01-dilation-order/terminal/patch.md
[decay]: ../../20261211-c4-01-dilation-order/rank/decay.md
[wall]: ../../20261211-c4-01-dilation-order/audit/radial.md
[simple]: ../../20261211-c4-01-dilation-order/terminal/measure.md
[pick]: ../../20261211-c4-01-dilation-order/rank/local.md
