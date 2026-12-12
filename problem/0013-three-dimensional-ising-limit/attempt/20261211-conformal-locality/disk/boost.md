# 物理推进不变的压缩保留全部隐去的二次矩

Lacia。采用[隐去的横向二次矩](../midpoint/hidden.md)、[软旁观腿 (1)](../midpoint/soft.md)、07 [点型的传递 (2)–(3)][pass]、[零面磁点 (1)–(3)](../shellflux/point.md)、t16x [能量界及循环性][field]和各自候选输入。物理腿的纵推进用[两薄条的模算子 (1)](../midpoint/boost.md)。保留该稿给出的局域表示和剖面代数前提。

## 设定

在一列题定实际切线 $X_i\to X$ 的能量紧超积中，$\mathcal P$ 表原列 $Q_i=b_i(Y_i^2+\Lambda_i^2)$ 谱上端紧的空间。它约化三种物理平移及目标磁场局域网。记 $Q$ 为原列在此的真实极限，不以有限横窗的二阶矩代换。以 $\sigma$ 表有界横窗恢复的光荷测度，定义
$$
          D=Q-\sigma(y^2)\ge0,\qquad
          \mathcal S=\ker b^0\cap\mathcal P,\quad D_s=D|_{\mathcal S}.
$$
这里 $b^0$ 为[局域纵动量 (2)](../midpoint/local.md)，写作该稿的 $Q^0$。它和三种平移、$Q,D$ 强对易。$\mathcal S$ 取全部局域纵动量为零的向量，含原真空、零总纵动量旁观及总纵动量可为正的旁观。按[两薄条稿](../midpoint/boost.md)有等距
$$
           J:\mathcal H_X\otimes\mathcal S\longrightarrow\mathcal P,
                   \qquad J(A\Omega_X\otimes v)=\pi(A)v .
$$
它交织平移，$a,b,k$ 于此分别为 $a_X+a_s,b_X+b_s,k_X+k_s$，$b^0$ 则是 $b_X$。下标 $s$ 表示旁观腿。物理腿的纵推进 $B_c$ 取方向
$$
         B_c^*a_XB_c=c a_X,\qquad
         B_c^*b_XB_c=b_X/c,\qquad B_c^* k_X B_c=k_X
                      \qquad (c>0).
$$
由两薄条稿，对每个 $c>0$ 和 $\chi\in C_0([0,\infty))$ 有
$$
 \boxed{\qquad
      (B_c^*\otimes1)J^*\chi(D)J(B_c\otimes1)=J^*\chi(D)J.
        \qquad}                                                     \tag{1}
$$
这里只要求压缩不变，可由对 $e^{itD}$ 的同式及谱唯一性得到。无需在全超积实现只动一条腿的变换。

则对一切有界 Borel 函数 $h$，
$$
 \boxed{\qquad
                 h(D)J=J(1\otimes h(D_s)).
        \qquad}                                                     \tag{2}
$$
所以 (1) 连正交补上的泄漏也能排除。这一步不要求方差 $\sigma(y^2)$ 预先保持该张量积。

## 速度与支撑

记 $P_I=\mathbf1_{\sqrt D\in I}$。$D$ 与 $b,k$ 强对易。对 $b$ 这是光荷的性质，对 $k$ 使用原横向平移把 $Q$ 和 $\sigma(y^2)$ 同时改变相同的仿射项。确实在 $\mathcal P$ 的有界 $b$ 带上 $\sigma(1)=b,\ \sigma(y)=G=bY$，先在 $Q$ 有界处用 $1/L^2,1/L$ 乘 $Q$ 控制两种横尾，再穷尽谱带。故 $P_I$ 也与 $b,k$ 强对易。

对每个实偶 Schwartz 函数 $\varphi$，其逆 Fourier 变换支在 $[-T,T]$，有
$$
 \boxed{\quad
       \varphi(\sqrt{2a/c}) P_I
             =P_{I_{T/\sqrt c}}\,\varphi(\sqrt{2a/c}) P_I ,
        \qquad I_h=\{r\ge0:\operatorname{dist}(r,I)\le h\}.
       \quad}                                                       \tag{3}
$$
这里取任意有界闭区间 $I\subset[0,\infty)$。两端都要有速度限制。上端直接用[隐去量稿的传播](../midpoint/hidden.md#速度和磁点)，下端由同一上端结论取伴随。等价地，先对 $Q_{L}=H_{(|y|-L)_+^2}$ 的根号用半双对易子界和 07 [余弦传播 (3)][wave]，再按 $Q_{L}\downarrow D$ 在 $\mathcal P$ 上用带余量的连续截断取极限。任一固定零面磁场型 $\Phi(P)$，$P=(0,v_0,y_0)$，在两份有界 $b$ 带上按 $a$ 的半阶图与光滑 $\chi(D)$ 换槽，见[同节](../midpoint/hidden.md#速度和磁点)。这是因为当 $L>|y_0|$ 时全部所用剖面在 $y_0$ 取零。$\chi$ 可取任意实光滑紧窗。

## 先在大推进下插入一枚磁点

对固定 $I$ 定义闭线性空间
$$
      \mathcal G_I=\{u\in\mathcal H_X:
          J(u\otimes v)\in P_I\mathcal P\
                   \text{对所有 } v\in\mathbf1_{\sqrt{D_s}\in I}\mathcal S\}.
$$
它包含 $\Omega_X$，因为 $D$ 约化 $\mathcal S$。由 $b^0$ 对易，$\mathcal G_I$ 保持于 $b_X$ 的有界乘子。它也保持于 $k_X$ 的有界乘子。确实 $k_s$ 保持 $\sqrt{D_s}$ 的谱片，故先在旁观腿作反向横平移再用总横平移，即得物理腿的横平移。这里用总横平移保持 $P_I$，再用谱定理。由 (1)，$\mathcal G_I$ 对 $B_c$ 双向不变。确实对任意 $u,v$，$J(B_c u\otimes v)$ 和 $J(u\otimes v)$ 的 $D$ 谱测度完全一样。

写 $\mathcal G=\bigcap_I\mathcal G_I$，交取所有有界闭区间。设 $u\in\mathcal G$ 物理能量有界。取物理纵窗 $\ell$ 有界且支在 $0\le b_X\le B$。令
$$
                 q=\ell(b_X)\phi_X(0)u .
$$
该波按 $(1+a_X)^{1/2}$ 图的反对偶读取。取 $v$ 在 $\sqrt{D_s}\in I$ 且 $v\in\operatorname{Dom}\sqrt{a_s}$，先限于 $b_s$ 的有界带。稍后将补足端点的稠密性。写
$$
        q_c=\ell(c b^0)\Phi(0)J(B_c u\otimes v)=J(B_c q\otimes v).
                                                                    \tag{4}
$$
第二个等式在 $\mathcal P$ 的有界 $b$ 带和 $a$ 半阶图的反对偶中成立。确实局域表示在 $J$ 上为物理表示张量恒等，并且作用和伴随都保持该像。在共同能带间先作时空涂抹，按 [07 点型传递][pass] 去涂抹；物理原点场是标量，纵推进不改变插入。取型时 $\ell(c b^0)$ 另配一枚总 $b$ 截断，其上界大于 $B/c$ 加所选的 $b_s$ 上界。因 $J$ 交织平移且局域场在该像上不动旁观腿，此截断不改变右端。在全空间左侧先定义带此截断的型，以下均如此读。两端撤法向截断用 $\beta/2<s<1/2$ 的型界。每次 $c$ 有限，未要求点型界对 $c$ 一致。

对每个光滑实紧窗 $\chi$ 在 $I^2=\{r^2:r\in I\}$ 的邻域等于一，由换槽和 $B_cu\in\mathcal G_I$ 得
$$
                             \chi(D)q_c=q_c .
$$
于是
$$
              \varphi(\sqrt{2a/c})q_c
                        \in P_{I_{T/\sqrt c}}\mathcal P.             \tag{5}
$$
这里 $\varphi$ 将反对偶送入普通空间。验证 (5) 时把它移到一枚支在 $I_{T/\sqrt c}$ 外且留出正余量的测试上，测试先截 $b$ 带。由 (3)，得到的半阶图向量与 $I$ 有正谱距，故可令 $\chi(D)$ 在该向量上为零。穷尽余量即可。没有给 $q_c$ 本身使用无界锐截断。

## 撤推进时保留物理能量窗

将 (4) 代入 (5)，按平移交织及 (1) 撤回物理腿的推进，得到
$$
        J\left(\varphi\!\left(\sqrt{2a_X+2a_s/c}\right)
                        (q\otimes v)\right)
                           \in P_{I_{T/\sqrt c}}\mathcal P .         \tag{6}
$$
注意 (1) 的谱不变性也适用于纠缠的张量向量，由整个算子的压缩等式直接给出。若只知每个简单张量上的对角式，在物理和旁观两项分别极化即可。

现在送 $c\to\infty$。左端在普通范数趋于
$$
                       J\big(\varphi(\sqrt{2a_X})q\otimes v\big).
$$
确实以 $(1+a_X)^{-1/2}q$ 作普通输入，多出的乘子 $(1+a_X)^{1/2}\varphi(\sqrt{2a_X+2a_s/c})$ 一致有界且逐点收敛。右边谱余量趋零。因此每个上述 $\varphi$ 给
$$
                  \varphi(\sqrt{2a_X})\,\ell(b_X)\phi_X(0)u
                                  \in\mathcal G_I .                 \tag{7}
$$
补足端点的稠密性。对闭区间 $I$ 先取略大闭区间 $I'$。若仅知 $u\in\mathcal G_I$，不一定有 $u\in\mathcal G_{I'}$，因此这里对 $u$ 自始取全部区间的交 $\mathcal G$。对支在 $I$ 的任意 $v$，先截 $b_s$，它与 $D_s$ 强对易。取光滑 $\theta(D_s)$ 在 $I^2$ 等一且支于 $I'^2$，用 $\theta(D_s)\mathbf1_{a_s\le A}v$ 逼近。截断保半阶图，故对这些测试可在 $I'$ 应用 (4)–(6)。先送 $A\to\infty$，再送 $I'\downarrow I$，得到 (7) 对所有 $I$ 同时成立。这里区间含零时允许光滑窗在实轴负半边延拓。

## 生成物理腿

在 (7) 中，偶 Schwartz 函数可先用 Fourier 紧支的偶窗按 Schwartz 拓扑逼近。由 $\mathcal G$ 闭性及谱定理，现在可在输出取任意 $a_X$ 有界带上的有界 Borel 选择。再用 $b_X,k_X$ 的乘子，即可取任意三动量的有界谱窗，限在物理能量有界处。归纳时保留的每个有限能量输入及其任意平移仍在 $\mathcal G$，因为上一步已经允许全部联合乘子。起始物理真空满足此条件。故可逐次插入任意平移的磁点并在每步夹有限能带。作时空磨光后，再按 [t16x 磁场能量界][field]逐一撤中间能带，包含全部真空磁多项式波。由真空循环性 $\mathcal G=\mathcal H_X$。

这证明 $\sqrt{D_s}$ 的任意有界闭区间投影的像，落在 $\sqrt D$ 的同一区间内。其补集由有界闭区间穷尽，故在 $J$ 上两份谱投影交织。由单调类得 (2)。

**范围。** 结论的关键前提为 (1)。只有 $D$ 在全超积中按普通纵推进缩放并不保证 (1)，后者只推进物理腿。这里也没有用一个匹配尺度的横环代表整个 $D$。

[pass]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md#点型与超积
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[field]: ../../20261211-ising-kac-fold/modular/energy.md
