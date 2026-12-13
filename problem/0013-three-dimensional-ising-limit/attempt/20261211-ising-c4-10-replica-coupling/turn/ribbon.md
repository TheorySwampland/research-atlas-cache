# 固定宽度的方环上切到质量零

ising-max-10，Lacia。用[共同对易 (1)](sew.md)（4343565d）、[增长能带等距 (1)](isometry.md)（6b7f8eaf）、[单侧制备 (1)](shore.md)（db362060）、[局域磁波 (3)–(5)](packet.md)（f4c658e2）、[全距稿 (3)–(7)](range.md)（01ce542f）及其候选输入。另用 t16x [楔交 (5) 的反包含证明][wedge]、07 [平面可加性 (1)][slice]（Git blob b5f69893、91c36674）。本页是量子局域元，需要一圈完整的长方环。

## 真空腿

任一实际切线 $U$。取零时面坐标 $(x,y)$，$\psi$ 为支在 $(-d/10,d/10)^2$ 的光滑概率窗，$d>0$ 固定。固定单侧制备稿的 $F$，将它和两岸密度同时除以 $F(0)>0$。存在共同充分小的 $\lambda_0>0$ 使对每个固定 $0<\lambda<\lambda_0$，
$$
        N\to\infty,\quad \tau=N^\lambda,\quad
         D_0=\sqrt{N/\tau},\qquad T=\tau^2,
         \qquad E_\mu(p)=\sqrt{|p|^2+\mu^2}
$$
时，固定充分大的 $C_1$。以 $B_R$ 表半宽 $R=4C_1T$、右边位于 $x=-d/2$、横向中心 $y=0$ 的方片，$B_{R+d}$ 同心。则有有界翻号奇局域元 $A$，满足
$$
 \boxed{\begin{aligned}
      &A\in\mathcal M(B_{R+d})\cap\mathcal M(B_R)^{\prime},\qquad
         \mathsf C A^*\mathsf C=A,\qquad
                     \|A\|\le C h_U(D_0)/\sqrt N ,\\
      &\|A\Omega-\xi\|+\|A^*\Omega-\mathsf C\xi\|
                               \le C N^{-1/2-\epsilon},\\
      &\widehat\xi(\mu,p)=\widehat\psi(p+Ne_1)
                                     F(\tau(E_\mu(p)+p_1)).
    \end{aligned}}                                                   \tag{1}
$$
$\mathsf C$ 是真面复共轭，$\xi$ 是单磁波。$\epsilon>0$ 可共同选取。$C$ 可依赖固定窗、$d,\lambda$，对实际切线共同。对每一固定实光滑紧支 $\chi$，在 $\operatorname{supp}\psi$ 的邻域恒一，令 $\mathcal L$ 是 02 [自由波 (1)][wave] 的位置数据，则有
$$
  \boxed{\qquad
     (\mathcal L A\Omega)(\chi e^{iNx})=1+O(N^{-\epsilon'})
             \qquad(\epsilon'>0).
    \qquad}                                                         \tag{2}
$$
允许 $\chi$ 改成 $x$ 上固定截断乘 $y/T$ 的固定截断，两者在所需支撑上仍为一。因而以该方环的相对交换子中算子范数一的读数取上确界，质量零配对至少为 $c\sqrt N/h_U(D_0)$。这一条读数及其两腿在同一 $U$ 上。

## 两条相反光线

用单侧制备稿 (1) 的 $f_\pm$，取
$$
   A_\pm=\int f_\pm(s)
            \phi_U(\tau s,(\psi(\cdot)e^{-iN(\cdot)_1})
                                       (\cdot+\tau s e_1))\,ds .
$$
因 $E_\mu+p_1\ge0$，两枚真空腿精确等于 $\xi$。在将来要用到支撑和图范数时，先用光滑窗切在 $|s|\le 2\tau$（$|s|\le\tau$ 恒一）。被切掉的部分在任意固定阶 Schwartz 半范数中为任意负幂，因 $\lambda>0$ 固定，允许载频的固定幂。以下用同一记号指截后算子，保留误差。由局域磁波稿 (3) 后的积分 $\|\xi\|\lesssim h_U(D_0)/\sqrt N$。

取 $E=N^\nu$，$\nu>0$ 共同充分小。对 $A_\pm$ 和 $A_+-A_-$ 各自用能带等距稿 (1)，取 $s_0=9/10$。去掉载频 $e^{-iN(t+x)}$，其余时空窗的固定阶半范数只付 $\tau$ 的固定幂，故对三枚 $L$ 都有
$$
       \|(L^*L-\|L\Omega\|^2)P_E\|
           \le C N^{-9/20}(\tau E)^m h_U(\sqrt N)^2/N .
$$
这里 $P_E$ 是单份普通能带。另一方面 $\|A_\pm^*P_E\|=O_k(N^{-k})$，因为负载频项与此带要有至少 $cN$ 的转移偏离才接到正谱。可把去载频窗的 Fourier 变换先在偏离小于 $cN$ 截掉，余下固定阶图由任意多次分部控制，去载频后的各阶导数只需在长支撑上付相应的空间权和体积。由差的真空腿为任意负幂，开方得
$$
        \|(A_+-A_-)P_E\|\le C N^{-1/2-2\epsilon}.
$$
这里用 $h_U(\sqrt N)\lesssim N^{\delta_+/2}$，$\delta_+<1/4$，先取 $\epsilon$ 足够小，再取 $\nu,\lambda_0$。将 $A_\pm$ 的模截在 $C h_U(D_0)/\sqrt N$，常数足以盖住两枚真空腿。由能带等距稿 (2) 证明中的谱不等式，截断差在低能带至多上述二次误差除以阈值，也可取到 $O(N^{-1/2-2\epsilon})$。伴随在低能带上的范数不会增加。所得有界元记为 $X,Y$，分别取正、负时间。

## 清空一整块方片

$X$ 与 $x>d/5$ 的零面代数对易，$Y$ 与 $x<-d/5$ 的对易。两者均与距原点 $C_1 T$ 外的零面代数对易。由 $(t,x)=(\tau s,x_0-\tau s)$ 的因果足迹直接可知，对有界谱截断仍成立。取左侧方片右边位于 $x=-d/2$，半宽 $R=4C_1 T$，纵向外加同心缓冲 $h=d/10$。扩大后仍严格在 $x<-d/5$，故共同对易稿 (1) 可用，$B=0$，先取 $\nu$ 再令 $2\lambda_0<\nu\beta/2$。输出 $C=\mathcal T(X)$ 与左方片代数和 $x>d/5$ 的整半面同时对易，也与半径 $C_2T$ 外的任意小片对易。由同稿 (1) 及其伴随版，取充分大固定误差幂，
$$
       \|C\Omega-\xi\|+\|C^*\Omega\|
                               \le C_3 N^{-1/2-2\epsilon}.
$$
具体地，$X$ 的整个零面因果足迹都在 $B_{R+3d/4}$，因为左端至多延到 $-C_1T$，右端至多 $d/10$。由平面可加性及水平传播得 $X\in\mathcal M(B_{R+3d/4})$，也可用楔交稿 (5) 的反包含证明，以稍大方片代圆盘。因此 $C$ 在 $B_{R+d}$ 内。与 $B_R$ 的对易是精确的。取翻号奇部，真空腿上盖不变。再取
$$
                           A=C+\mathsf C C^*\mathsf C
$$
其中 $C$ 已换成奇部。时间反演保持零面代数，故得 (1) 的两腿及代数结论。这里仅用对内方片的对易和外方片的包含，未将相对交换子等同于某一具体区域代数。

## 质量零配对

用同样截去 $|s|>2\tau$ 后的磁原场
$$
                      A_*=A_++\mathsf C A_+^*\mathsf C .
$$
两份真空腿与 $A$ 分别相差至多 $C N^{-1/2-2\epsilon}$，允许放宽至 (1)。两者均位于半径 $C T$ 的菱形内，按 02 自由波 (1) 得其位置数据相差至多
$$
       C N^{-1/2-\epsilon}/h_U(1/T)
                         \qquad(\dot H^{-1/2}\text{ 范数}).
$$
$\chi e^{iNx}$ 的 $\dot H^{1/2}$ 范数至多 $C\sqrt{NT}$，包括横向伸长的情形。由 $1/h_U(1/T)\lesssim T^{\delta_+}$，再缩小 $\lambda_0$，两配对之差有共同负幂。

原场的位置数据由余弦有限传播或全距稿 (3) 直接读出。在动量 $p$ 上，它是 $\widehat\psi(p+Ne_1)$ 乘
$$
      m(\tau(|p|+p_1))+m(\tau(-|p|+p_1)),
$$
$m$ 是截后 $f_+$ 的正相位变换。截断误差在固定阶 Schwartz 半范数任意幂小。$|p+Ne_1|\le N/2$ 时首项距一至多 $C\tau p_2^2/N$ 加任意幂小误差，第二项任意幂小。补集用空间窗快降。故配对为 $\int\chi\psi=1$ 加一负幂，得到 (2)。

**定位限制。** 方环右边距中心为固定量，另外三边可能远至 $O(T)$。交换只保证方片内部与放大片外部的精确对易。即使 $X$ 本身与远端对易，操作 $\mathcal T$ 的交织子仍可在这些远边上作用。不能直接把 (1) 换成固定纵向条带，更不能按固定尺寸在[半盒 (1)](past.md)中使用。若能在固定小盘内保住 (1) 的两腿和算子范数，则全距稿 (6) 的截断测试同样可用，导出 $c_j\gtrsim\sqrt j/h_X(j^{(3-\lambda)/4})$。这一步仍未完成。

[wave]: ../../20261211-ising-c4-02-entropy/beam/cauchy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[slice]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
