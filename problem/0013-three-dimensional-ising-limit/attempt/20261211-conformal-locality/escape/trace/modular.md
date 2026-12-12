# 共同代数上的实模时间和固定频带

使用[小菱形的 Bures 距离 (1)](bures.md)及其共同代数前提。以下 Hilbert 空间计算只用标准形式的 Tomita 定理及自然锥的基本性质，与 t16x [自然锥实现](../../../20261211-ising-kac-fold/modular/rank.md)使用同一真空标准形式。取任意两份忠实正规态 $\varphi_i$。例如取 $X,Q$ 在同一有界真面片上的两份真空态，局域代数经[零时面同构 (2)](screen.md)识别。若使用增广盘，要求该盘与取同一底片的代数有这份识别。

在共同标准表示中令 $\Omega_i$ 为这两态的自然锥实现，$\Delta_i$ 是模算子，$K_i=-(2\pi)^{-1}\log\Delta_i$，$J$ 是共同模共轭。写
$$
             \epsilon=\sqrt2\,d_{\rm B}(\varphi_1,\varphi_2).
$$
因自然锥的性质，$\|\Omega_1-\Omega_2\|\le\epsilon$，下文给出用到的具体论证。对任意 $A,B$ 属于共同代数 $\mathcal M$，任意实 $s$，有
$$
 \boxed{\begin{aligned}
  &\left|\langle\Delta_1^{1/4} A\Omega_1,
                      e^{isK_1}\Delta_1^{1/4}B\Omega_1\rangle
       - \langle\Delta_2^{1/4} A\Omega_2,
                      e^{isK_2}\Delta_2^{1/4}B\Omega_2\rangle\right|
                   \le C(1+|s|)\epsilon\|A\|\|B\|,\\
  &\|g(K_1)e^{isK_1} A\Omega_1-g(K_2)e^{isK_2} A\Omega_2\|
                   \le C(1+|s|)\epsilon\|A\|\,
                            [N(g)+N(e^{\pi\,\cdot}g)] .
 \end{aligned}}                                                     \tag{1}
$$
约定 $N(g)=\int(1+|t|)d|\lambda|(t)$，其中 $g(k)=\int e^{itk}d\lambda(t)$。第二行仅在两个范数都有限时使用。例如可取 $g(k)=e^{-\pi k/2}\chi(k)$，$\chi$ 为任意固定紧支光滑模谱窗，也可取 Gaussian 窗。这一行是在**同一组自然锥实现**中的向量比较，允许多个测试同时使用。

## 同一个非对角模算子

先说明距离控制。自然锥中两向量 $\Omega_i$ 给出正半定的型
$$
                (a,b)\longmapsto
              \langle\Omega_1,a J b J\Omega_2\rangle,\qquad a,b\in\mathcal M .
$$
因为 $a J a J$ 保持自然锥，且锥自对偶。故对任意交换子代数中的收缩 $V=JbJ$，以 $1,b$ 作 Cauchy 得
$|\langle\Omega_1,V\Omega_2\rangle|^2\le\langle\Omega_1,\Omega_2\rangle$。
任意共同实现的内积都是这种读数，由两份循环表示到该共同实现的等距交织取伴随后相乘即可。因而
$\langle\Omega_1,\Omega_2\rangle\ge(1-d_{\rm B}^2/2)^2$，得所述距离界。

在 $\mathcal H\otimes\mathbb C^{2\times2}$ 让 $M_2(\mathcal M)$ 按左矩阵乘法作用，取循环分离向量 $\operatorname{diag}(\Omega_1,\Omega_2)$，共同归一因子省略。Tomita 算子把第 $ij$ 格的 $A\Omega_j$ 送到第 $ji$ 格的 $A^*\Omega_i$，其闭包的反酉部分是转置格子后作用 $J$。为验证后一点，在单格把
$$
                    A\Omega_j\longmapsto J A^*\Omega_i
$$
取闭包。它为正，因为 $\langle A\Omega_j,J A^*\Omega_i\rangle$ 是前述自然锥配对。它也自伴，确实由放大代数的 Tomita 伴随定理，其伴随的核由 $Jb' \Omega_i$ 作为输入，输出为 $b'^*\Omega_j$，其中 $b'\in\mathcal M'$。写 $b'=J A J$ 后恰是同一初域和作用。记这个正自伴算子为 $\Delta_{ij}^{1/2}$，$K_{ij}=-(2\pi)^{-1}\log\Delta_{ij}$。特别
$$
                   e^{-\pi K_{12}} A\Omega_2=J A^*\Omega_1 .
                                                                    \tag{2}
$$
各对角格给原来的 $K_i$。

在放大代数的模群下，左上角的 $A$ 变为 $\alpha_s^1(A)=e^{isK_1}A e^{-isK_1}$，这是从第 $11$ 格读出的，格子投影不变。观察其在第 $12$ 格的作用，得
$$
            e^{isK_{12}} A e^{-isK_{12}}=\alpha_s^1(A).
$$
同样在放大代数的交换子上取右下角算子，从第 $22$ 格读出其在第 $12$ 格作用为 $e^{isK_2} A'e^{-isK_2}$，$A'\in\mathcal M'$。

置 $\eta_s=e^{is K_{12}}\Omega_2$。由 (2) 在 $A=1$ 的等式，及
$|e^{isk}-1|\le C(1+|s|)|e^{-\pi k}-1|$，有
$$
             \|\eta_s-\Omega_i\|\le C(1+|s|)\epsilon,\qquad i=1,2 .
$$
另一方面 $e^{isK_{12}}\Omega_1=e^{-\pi K_{12}}\eta_s$，与 $\eta_s$ 的距离就是 $\|\Omega_1-\Omega_2\|$。结合两种共轭，
$$
 \boxed{\begin{aligned}
     \|e^{isK_{12}} A\Omega_2-e^{isK_1} A\Omega_1\|
             &\le C(1+|s|)\epsilon\|A\|,\\
     \|e^{isK_{12}} A'\Omega_1-e^{isK_2} A'\Omega_2\|
             &\le C(1+|s|)\epsilon\|A'\| .
 \end{aligned}}                                                     \tag{3}
$$

## 两种读法

由 Tomita 公式，(1) 首行中的第 $i$ 个内积等于
$\langle A'\Omega_i,e^{isK_i}B\Omega_i\rangle$，$A'=JA^*J$。对 $i=1$ 将第二槽按 (3) 换为 $e^{isK_{12}} B\Omega_2$。把酉搬到第一槽，再用 (3) 第二行，得到 $i=2$ 的内积及所列总误差。

为得向量比较，先用 (3) 第一行卷积 $g$ 的 Fourier 测度，再用 (2) 换为
$$
       g(K_{12})e^{isK_{12}} A\Omega_2
             =(e^{\pi\,\cdot}g)(K_{12}) e^{isK_{12}} A'\Omega_1 .
$$
用 (3) 第二行卷积另一份 Fourier 测度，换为同样的 $K_2,A'\Omega_2$。最后由第 $22$ 格的 (2) 消去 $e^{\pi K_2}$，即得 (1)。全程 $K_{12}$ 可以有双侧无界谱，乘 $e^{-\pi K_{12}}$ 只用 (2) 的指定域。

## 真面磁窗

以 $A$ 为共同零时面的实线性磁窗，规定两态下二次矩均至多一。由 Wick 界有共同次高斯尾。取 $0<\epsilon<1/2$，在 $C\sqrt{\log(2/\epsilon)}$ 处作双侧谱截断，足够大的绝对常数 $C$ 使两个真空波的截断误差至多 $\epsilon^2$。截断差是实的，故 $\Delta_i^{1/4}$ 的图误差也不增，用 $\|\Delta_i^{1/2} A\Omega_i\|=\|A\Omega_i\|$ 对实截断差插值。于是 (1) 第二行对磁窗只须把 $\|A\|$ 换为 $C\sqrt{\log(2/\epsilon)}$。

首行两枚同类磁窗对**所有实模时间**均无需对数。确实在用 (3) 第一行替换的那一步，误差就是
$$
        \langle A'\Omega_1,\alpha^1_s(B)(\Omega_1-\eta_s)\rangle.
$$
移过 $\alpha^1_s(B)$ 后，同交换子中的 $A'$ 强对易，因而
$$
   \|\alpha^1_s(B)^* A'\Omega_1\|\le
                      \varphi_1(A^4)^{1/4}\varphi_1(B^4)^{1/4} .
$$
这里用联合谱 Cauchy 和模不变性。第二次替换时，误差中有
$e^{-isK_{12}}\Omega_1-\Omega_2$，将另一因子 $e^{-isK_2}A'e^{isK_2}$ 移到 $B\Omega_2$ 一侧即可用同样的四次矩上盖。两步先作有界实谱截断，再由四分之一次幂图收敛去掉。于是 (1) 第一行对这样的 $A,B$ 右侧可取 $C(1+|s|)\epsilon$。

因此在[局部距离的幂版](bures.md#小菱形真空态的-bures-距离)中，对固定模谱窗和 $|s|\le C(1+|\log R|)$，上述磁窗比较仅需将严格大于一的指数略减。这里允许磁窗改变形状，只要它们的支撑仍在同一片中且二次矩满足所用上盖。没有得到未作频带平滑的四分之一次幂**向量**的同一线性估计，也没有把同一菱形的识别推广到无穷远端的截锥。

## 同一外片内同时比较

设一族较小代数 $\mathcal N\subset\mathcal M$ 各自也以两份原物理真空为循环分离向量。先由外片 $\mathcal M$ 的自然锥将两个物理表示识别。则 (1) 第二行可在**这一个识别**下同时用于每个 $\mathcal N$ 的模算子，右侧仍取外片的 $\epsilon$，只增大绝对常数。因而不同内片在各自模时间的结果可以再作向量之差或取交叉内积。

确实，保留 $\Omega_2$，把 $\Omega_1$ 在 $\mathcal N$ 上的态换为以 $\Omega_2$ 为准的自然锥实现 $\widetilde\Omega_1$。限制态的距离不增，因为任一外片的共同表示也是内片的共同表示。故 $\|\widetilde\Omega_1-\Omega_2\|\le\epsilon$。由循环性，$A\widetilde\Omega_1\mapsto A\Omega_1$ 给一枚 $V\in\mathcal N'$ 中的酉，$(V-I)\widetilde\Omega_1$ 的范数至多 $2\epsilon$。两种代表的内片模算子由 $V$ 共轭。对 $A\in\mathcal N$，若 $\widetilde K_1$ 是内片自然锥代表的生成元，
$$
      g(\widetilde K_1)e^{is\widetilde K_1} A\widetilde\Omega_1
                 = \left(\int \widetilde\alpha_{s+t}^1(A)\,
                                      d\lambda(t)\right)\widetilde\Omega_1 .
$$
括号内为 $\mathcal N$ 中的弱积分，范数至多 $N(g)\|A\|$。故把 $V-I$ 作用到整个向量只花 $2\epsilon N(g)\|A\|$，如所需。真实磁窗可沿用谱截断。这里共同的是零时面代数，未假定任意倾斜开片也由同一酉识别。
