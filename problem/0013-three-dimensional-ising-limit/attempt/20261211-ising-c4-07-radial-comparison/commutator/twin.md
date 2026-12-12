# 双无质量的弱极限不丢失任何对称方向

本端 ising-c4-07，Lacia。沿用[方向无关性 (1)–(4)](frame.md)和[跨锥平移荷](charge.md)的单切线候选输入。另用 02 [全空间有界剖面连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)及[共同测试的连续性](../../20261211-ising-c4-02-entropy/infinite/weak.md#共同向量族)。$X$ 仍假设有单原子层。结论如下。

选任意 $\delta_i\downarrow0$ 使 $X_i=X_{\delta_i}\to X_*$，再取子列使全部 $D_i=D_{\delta_i}$ 逐向量弱收敛到
$$
        D:\mathfrak h\otimes\mathfrak h\longrightarrow\mathcal H_{X_*}.
$$
这总是可行的，因为共同磁测试与源空间各有可数稠密表且 $\sup_i\|D_i\|\le\sqrt2$。记 $\Pi=(1+\Sigma)/2$ 为对称化投影。则
$$
    \boxed{\qquad
       D^*D=\lambda\Pi,\qquad 0<\lambda\le2 .
       \qquad}                                                       \tag{1}
$$
$D$ 的值域正交于真空且翻号偶，因采取相同翻号的内部单位向量两次。$D$ 交织全部连通 Poincaré 变换。

## 非零

沿用[有限重数稿](finite.md#两份测试)的 $\xi,\eta,s,m$，在第 $i$ 枚纤维取同一内部方向对应的两锥场 $A_i,C_i$。用[平移荷 (1)](charge.md)的 $q_i\perp\Omega_i$。则 $q_i$ 强趋于 $q_*$，因为[荷的构造 (2)](charge.md)的每个固定截断均由共同的应力测试给出，按 02 的共同测试稿强收敛，余项有一致的强范数上盖。写 $U_i(s)=e^{is a_{\delta_i}}$。有
$$
 \begin{aligned}
       \langle C_i\Omega_i,b A_i\Omega_i\rangle&\to m\ne0,\\
  (1-P_{\Omega_i}) C_i A_i\Omega_i
           &=U_i(s)D_i(U_0(-2s)\xi\otimes\eta)+o(1).
 \end{aligned}                                                       \tag{2}
$$
这可用[有限重数 (3)](finite.md)。下面给只需有界截断的版本，从而本页不必援引熵提升。

记 $A_{i,K},C_{i,K}$ 为自伴谱截断。对沿 $v$ 的实光滑概率核 $\varphi\in C_c^\infty((0,\epsilon))$，将 $A_{i,K}$ 换成
$$
       A_{i,K,\varphi}=\int\varphi(t)\operatorname{Ad}(e^{itb})A_{i,K}\,dt .
$$
仍在右锥且真空向量在 $b$ 的域中。代入[平移荷 (1)](charge.md)。先固定 $\varphi,K$ 取 $i\to\infty$ 的上极限。左端由[换轴稿 (2)](frame.md)与 $\|b\widehat\varphi(b)\|<\infty$，在 $O_\varphi(K^{-2})$ 内等于
$$
                 m_\varphi=\langle\eta,b\widehat\varphi(b)
                                               U_0(-2s)\xi\rangle .
$$
右端的乘积用[换轴稿 (3)](frame.md)逐 $t$ 检查，左场在前，外部变换是向正 $u$ 移 $s$。去掉真空项，按[方向无关性 (4)](frame.md)及弱极限，和 $q_i$ 的配对在 $O(K^{-1})$ 内趋于
$$
       \left\langle q_*,
              D(U_0(s)\eta\otimes U_0(-s)\widehat\varphi(b)\xi)
       \right\rangle .
$$
过积分时固定 $K$ 有一致上盖，(3) 的误差常数不随 $t$ 变化。令 $K\to\infty$，再取 $\varphi$ 为近似单位，得
$$
        m=\mathcal I\left(q_*,D(U_0(s)\eta\otimes U_0(-s)\xi)\right)
                         \ne0 .                                     \tag{3}
$$
这一路只使用[有限重数稿](finite.md)中两份测试及 $V$ 共轭场的有限层公式，未使用其中的无界乘积 (3)。式 (2) 的第二行若不假定全网图界，可始终替换为此处的截断配对。

## 交织与交换子

由[方向无关性 (4)](frame.md)和固定 Poincaré 变换保持强收敛，取弱极限得 $U_*(g)D=D(U_0(g)\otimes U_0(g))$。此外对每个实 $f\in C_b(\mathbb R)$ 有
$$
        e^{iH_{f,X_*}}D=D\,\exp\big(i b_1 f(Y_1)+i b_2 f(Y_2)\big).
                                                                    \tag{4}
$$
此式在每个 $D_i$ 上精确成立。02 的[全空间连续性](../../20261211-ising-c4-02-entropy/infinite/operator.md)给 $h_f=H_f/b$ 在强列上强收敛。加上 $b$ 的有界连续函数强收敛，先在 $b$ 的有界带以连续截断及多项式逼近，再用谱紧性去掉截断，即给两侧酉和伴随所需的强连续性。真空部分单列，真空外没有 $b=0$，见[相加稿](../chart/addition.md)首节。

所以 $D^*D$ 在对称子空间上与无序两点测度 $\sum b_i\delta_{Y_i}$ 的全部乘法对易。用可数连续紧支测试确定测度，两个 $Y_i$ 几乎处处不相等，故给出全部对称乘法。在 $Y_1<Y_2$ 上标量函数的表示中该代数极大交换。因此将其对称延拓后，$D^*D$ 在对称子空间上为实函数 $w(b_1,Y_1;b_2,Y_2)$ 的乘法。

与 $u$ 平移的交织推出 $w$ 不依赖两份 $Y$。具体将 $b_1<b_2$ 作为基本域，在每份 $b_1,b_2$ 上保留整个横面，避免把演化误作在有序的 $Y$ 半面上自由传播。两动量相同为零测集。[交换重叠稿](exchange.md#横变量独立)的非零高斯核给出 $w=w(b_1,b_2)$。将其写回两份动量，空间旋转半圈把 $b_i$ 换为 $k_i^2/(2b_i)$。交织给
$$
            w(b_1,b_2)=w(k_1^2/(2b_1),k_2^2/(2b_2))
                                     \quad\text{几乎处处}.
$$
固定几乎任意 $b_1,b_2$，右侧两自变量的谱型是整个正象限的 Lebesgue 型，所以 $w$ 常数。由 (3) 非零，又 $D=D\Pi$，证 (1)。
