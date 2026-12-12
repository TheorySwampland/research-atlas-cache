# 零纵动量旁观波保留一根横坐标

Lacia。逐列固定题定的实际磁切线 $X_i\to X$，不要求原列真空表示的重数放大穷尽整个超积。采用[零纵动量输出](zero.md)中所列的点型、07 局部正规与真空支撑、08 [二次剖面紧性 (1)–(5)][tight]、07 [余弦传播 (3)][wave]、t16x [磁场能量图及循环性][field]和各自上游的候选前提。以下用[双锥支撑 (1)](cone.md)分离其余谱。

## 断言

使用 07 的能量紧超积 $\mathcal L$，光向坐标 $2ab=k^2+M^2$，真二次剖面 $Q_i=b_i(Y_i^2+\Lambda_i^2)$，$Y_i=i\partial_{k_i}$。记 $\mathcal P$ 为原 $Q_i$ 谱上端紧的闭空间，$Q$ 为在其上的极限算子。本文 $Q$ 始终为二次剖面，非横向总量。写
$$
     \mathcal K_s=\mathcal P\cap\ker b\ominus\mathbb C\Omega,\qquad
     \mathcal U:\mathcal H_X\otimes\mathcal K_s\longrightarrow\mathcal L,
         \qquad A\Omega_X\otimes v\mapsto\pi(A)v .
$$
$\pi$ 为目标网的[局部正规表示][local]。$\mathcal U$ 是等距。存在表示
$$
  \boxed{\qquad
      \mathcal K_s=L^2(\mathbb R_p;\mathcal D),\quad
        2a_s=p^2+A_s,\qquad Q_s=Z^2+C_s,\quad Z=i\partial_p ,
          \qquad}                                                   \tag{1}
$$
其中 $A_s,C_s$ 为 $\mathcal D$ 中非负自伴算子，不要求它们对易。下标 $s$ 指限于这份旁观空间。主要结论是，对任意 $L>0$，
$$
 \boxed{\quad
        x\in\mathcal P,\quad \mathbf1_{Q\le L^2}x=x
          \quad\Longrightarrow\quad
        (1\otimes\mathbf1_{|Z|>L})\mathcal U^*x=0 .
       \quad}                                                       \tag{2}
$$
因此对任意物理腿，不只单磁腿，真实位置预算仍控制这一根旁观横坐标。特别地，$\mathcal U^*x$ 在真空第一因子以外的部分有
$$
 \boxed{\quad
      \|\mathbf1_{\{b\ge b_0,\ M\le t\}}\mathcal U^*x\|
           \le C\min(1,\sqrt{L t/\sqrt{b_0}})\,\|x\|,
                \qquad b_0,t>0 .
          \quad}                                                    \tag{3}
$$
这里 $b,M$ 在左边是两腿的总量。尚未由此证明 $\mathcal U\mathcal U^*$ 与实际 $Q$ 强对易，也未把 $Z^2$ 当成整个长度。

## 旁观空间的表示

由[二次剖面紧性][tight]，$\mathcal P$ 约化平移。由[空间直线定理][ground]，$\ker b$ 中每一向量的局域态都是其范数平方乘真空态，因为 $k=0$，可先截能量再撤去。极化和循环性给 $\mathcal U$ 的等距性。其像约化局域代数和平移，平移在张量积上为两腿之和，旁观腿只有 $a_s$ 可非零。局域磁场在共同有界能带间的点型在此处是物理磁场张量恒等，参见[零纵动量稿 (2)](zero.md#低质量入射与物理真空腿)。算子 $\mathcal U^*$ 把像的正交补送到零。

在原非真空表示，先把 $k_i$ 换成 $p_i=k_i/\sqrt{b_i}$，吸收 Jacobian 后外横轴为普通 $L^2(dp_i)$。则
$$
         2a_i=p_i^2+M_i^2/b_i,\qquad
         Q_i=Z_i^2+b_i\Lambda_i^2,\qquad Z_i=i\partial_{p_i}.
$$
$\mathcal K_s$ 的向量均可用逐项正 $b_i$、沿超滤集中在 $b_i=0$ 的列作代表。外轴的两个谱 $p_i,Z_i$ 都紧，另两枚内部量的谱也各紧。这些条件反过来给出所需二次剖面和能量紧性。由 $\mathbf1_{|p|\le R}\mathbf1_{|Z|\le R}$ 在一维外轴上是紧算子，每一份这样的列都可在超积里用普通外波乘内部列的有限和逼近。确切地，先取大 $R$，再在外轴对该乘积作有限秩算子范数逼近。对外波取偏内积不改变 $b_i\to0$ 和内部两种紧性。反之任一固定普通外波乘满足这三项的内部列都合格。它们张成给 (1)，内部两个生成元由有界连续演算取极限。这里用的是原列的非真空部分，未在极限中拿零纵动量作除数。

## 二次剖面上的速度

对实 $c$ 记
$$
             L_c=2a-2ck+c^2 b .
$$
它非负，且在上面的两腿上为 $L_c^X\otimes1+1\otimes(p^2+A_s)$。在 $\mathcal P$ 上，$\cos(t\sqrt{L_c})$ 及 $\sin(t\sqrt{L_c})/\sqrt{L_c}$ 将 $\sqrt Q\le L$ 送入 $\sqrt Q\le L+|t|$。

确实在原网 $c=0$，用 $\sqrt{Q_i}$ 的有界截平逼近。[08 二次剖面稿 (4)][tight]中的链式给 $2a_i$ 对这些窗的半双对易子至多一，先在根号下加正常数并截平大端即可。由 [07 传播 (3)][wave]得余弦传播。也可直接在每个正 $b_i$ 上，对 $k_i^2+M_i^2$ 用位置函数 $\sqrt{Y_i^2+\Lambda_i^2}$，再把传播时间除以 $\sqrt{b_i}$。非零 $c$ 仅把横动量平移 $c b_i$，保持 $Q_i$。真空单独保持。传到超积时先用有余量的连续窗截 $\sqrt Q$，再送余量趋零，正弦商由余弦积分得到。

## 用一枚物理腿作测试

令 $\mathcal G$ 为 $\mathcal H_X$ 中所有满足以下性质的向量 $u$，
$$
  \mathbf1_{|Z|>L}(\langle u|\otimes1)\mathcal U^*x=0
      \quad\text{对一切 }L>0,\quad x=\mathbf1_{Q\le L^2}x\in\mathcal P .
                                                                    \tag{4}
$$
它是闭线性空间，且含 $\Omega_X$。后一句用 $\mathcal U(\Omega_X\otimes v)=v$ 和 $\mathcal K_s$ 约化 $Q$，再用 (1)。事实上 $\ker b$、真空投影都和二次剖面强对易。以下证明一个归纳步。若 $u\in\mathcal G$ 有物理能量上界，$E_X$ 为物理能量，则对每个 $D<\infty$，
$$
     \boxed{\qquad
       \ell(a_X,b_X,k_X)\,\mathbf1_{E_X\le D}\,\phi_X(0)u\in\mathcal G
                   \quad(\ell\text{ 任意有界 Borel 函数}).\qquad}   \tag{5}
$$
$\phi_X(0)$ 按点型读。只要求两端截带后是普通向量。

首先固定 $B<\infty$ 和有界 Borel 函数 $\chi$ 支在 $0\le b\le B$。令
$$
         d=\chi(b_X)\phi_X(0)u,\qquad
           d_c=(1+L_c^X)^{-1/2}d .
$$
由[磁点 (2)–(3)][point]，$d_c$ 是普通向量。确实在固定 $b$ 上盖下 $L_c^X$ 的一加图与 $1+a_X$ 可比，而点型的法向代价可取小于半阶。对 (4) 中的 $x$ 置
$$
       w(t)=(\langle d|\otimes 1)
                  \frac{\sin(t\sqrt{L_c})}{\sqrt{L_c}}\mathcal U^*x .
$$
定义时先用 $d_c$ 再把 $(1+L_c^X)^{1/2}$ 放到正弦商上。由张量和，$w(t)$ 为 $\mathcal K_s$ 的普通向量。

其支撑满足
$$
                          |Z|\le L+|t| .                             \tag{6}
$$
取 $v\in\mathcal K_s$ 支在 $|Z|>L+|t|$，先留严格余量并使 $v\in\operatorname{Dom}\sqrt{a_s}$。这样的向量稠密，因在 $Z$ 轴上可用光滑紧窗，在 $\mathcal D$ 上可截 $A_s$。按 (4)，$\eta=\mathcal U(u\otimes v)$ 与所有 $\sqrt Q\le L+|t|$ 的波正交，留出的余量可同样加到后者。$\eta$ 在法向半阶图内且 $b$ 带有界。另一槽取
$$
        \psi=\bar\chi(b)\,
                  \frac{\sin(t\sqrt{L_c})}{\sqrt{L_c}}x .
$$
它也在同一类图内，且由传播支于 $\sqrt Q\le L+|t|$。选实光滑 $\vartheta(Q)$，在后一带为一，在加上所留余量以外为零，把它视为原列紧支连续演算。由 [08 磁点换槽 (5)][tight]，
$$
     \langle v,w(t)\rangle=\langle\eta,\phi(0)\psi\rangle
         =\langle\vartheta(Q)\eta,\phi(0)\psi\rangle=0 .
$$
这里超积的紧支连续演算在 $\mathcal P^\perp$ 上为零，故不要求 $\eta$ 本身属于 $\mathcal P$。图等式可先于能带测试使用，再以 [08 截断的半阶界][tight] 和点型连续性撤带。得 (6)。

## 同时分开三个物理动量

在[双锥引理 (1)](cone.md)中，取
$$
 \begin{gathered}
        P=L_c^X\otimes1+1\otimes A_s,\qquad
                D=\langle d_c|\otimes1,\\
        v(p)=C(\mathcal U^*x)(p),\qquad
        C=(1+L_c^X)^{1/2}(1+P)^{-1/2}.
 \end{gathered}
$$
此处 $C$ 为收缩，用于将引理的 $(1+P)^{1/2}$ 修正为 $(1+L_c^X)^{1/2}$，不含外变量 $p$。由 (6)，对任意有界 Borel 函数 $\ell$，$(\langle d_c|\otimes1)\ell(P)C\mathcal U^*x$ 支在 $|Z|\le L$。还可在输出上乘 $A_s$ 的任意有界 Borel 函数，因其与 $Z$ 强对易。由简单函数及单调类，这给出对 $(P,A_s)$ 的联合有界 Borel 函数的结论。在 $A_s$ 的任意有界带上 $C^{-1}$ 有界，可以抵消 $C$，再乘 $(1+P-A_s)^{1/2}e^{-r(P-A_s)}$，$r>0$。最后按 $A_s$ 的截断趋恒等撤带，得
$$
                        e^{-r L_c^X}d\in\mathcal G .
$$

现把 $c$ 取所有实数。因 $\chi$ 可任意选择且 $b_X\le B$，在 $e^{-rL_c^X}$ 中可抵消 $e^{-rc^2 b_X}$。于是
$$
               e^{-2r a_X+2rc k_X}d\in\mathcal G .
$$
左边关于 $c$ 整全纯，因为 $|k_X|\le\sqrt{2 B a_X}$。按闭子空间的全纯唯一性，取纯虚 $c$ 可得任意横动量 Fourier 因子。再以 $r$ 在右半平面内全纯延拓，取得任意 $a_X$ 的 Fourier 因子，保留一枚固定正实部。$b_X$ 因子原本任意。由联合谱的 Fourier 唯一性及闭包，得到任意三个动量的有界 Borel 选择，在能量紧带上再除去正指数权。取 $B$ 充分大，证 (5)。

## 稠密性和一次应用

由 (5) 逐次插入磁场及能量截断，可得 $\mathcal G=\mathcal H_X$。确切地，在两能带间，任意时空平移的磁点由两端平移乘子得到，已生成的每个有限能带向量均允许再作这些乘子。再作光滑紧支时空涂抹。从真空出发的每份固定有限乘积，可按[磁场能量界][field]在中间依次插入能量截断，在普通范数中趋于原乘积。由同稿的真空循环性结论即得。故 (4) 对全部物理腿成立，给出 (2)。

最后在 $b\ge b_0$，$M^2=m_X^2+b(p^2+A_s)$，$m_X$ 是物理腿的质量。这一带上的 $|p|$ 因而在 $M\le t$ 时至多 $t/\sqrt{b_0}$。$b$ 的投影作用在物理腿，与 $Z$ 交换。由 (2) 和外轴上一维 Fourier 区间估计，直接得到 (3)。

**限度。** (2) 是对 $\mathcal U^*$ 的单向支撑。仅按谱投影的序，不能把 $\mathcal U\mathcal U^*$ 与真实长度谱交换，也不能把 $\mathcal U^*x$ 的软坐标截断换成先对 $x$ 作相同截断。

[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[point]: ../shellflux/point.md
[pass]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md
[field]: ../../20261211-ising-kac-fold/modular/energy.md
