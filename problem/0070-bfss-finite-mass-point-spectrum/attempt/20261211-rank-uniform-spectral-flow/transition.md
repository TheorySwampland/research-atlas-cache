# 不同能量间的四极矩与两个谱和式

设 $W:\mathcal F\otimes V\to\mathcal H_N$ 是[旋转推导](rotation.md) 中能量 $E>0$ 的一个不可约超多重态，假设 $\langle\alpha^2\rangle_W<\infty$。所有正能本征值均允许有简并。以下用半 BPS 二次多项式确定不同能量之间的矩阵元结构，继而把[同能压缩交换子](polarization.md) 与整个剩余谱的响应联系。这里的半 BPS 指该多项式与八个复超荷对易，输入态本身具有正能量。与 [Muramatsu §3.2](https://arxiv.org/html/2612.14822v1#S3.SS2) 的零能输入情形相区别，本推导保留输入和输出两套 Clifford 作用。

## 结论

以 $\mathcal U=\operatorname{Sym}^2_0\mathbb C^9$ 表示 44 维无迹对称张量，对其实正交归一基 $a$ 写 $A(a)=\operatorname{tr}(aA)$。用 $\Pi(d\lambda)$ 表示 $h_N$ 的投影值测度。定义正测度
\[
 \mu(d\lambda)=\frac1{44}\sum_a
   \tau\big((A(a)W)^*\Pi(d\lambda) A(a)W\big).
\]
总质量为 $\langle\alpha^2\rangle_W/44$。每个单位实方向 $a$ 有相同的谱测度，因为归一化输入迹及谱投影旋转不变。下文构造支撑在 $\lambda\ne E$ 的有限实符号测度 $\beta$，满足
\[
 \boxed{\quad
 \int d\beta=\frac1{72E^2},\qquad
 \int (1-\lambda/E)^2\,d\beta=0 .
 \quad} \tag{1}
\]
两个积分均绝对收敛。设 $y=\lambda/E$，定义
\[
 H(t)=\frac{1-t}{(1+t+t^2+t^3)^2},\qquad 0\le t\le1.
\]
有较强的符号和大小控制
\[
 \begin{array}{ll}
 0\le d\beta\le H(y)d\mu, &0\le y<1,\\
 |d\beta|\le y^{-5}H(1/y)d\mu, & y>1 .
 \end{array} \tag{2}
\]
高能侧的正部还可把 $H(t)$ 换成 $(1-t)^3/(1-t^8)$。这给出关于能量分布的限制，尤其不能把整个同能层外的响应任意移到高频。它不保证响应中存在第二个原子。

## 不等能矩阵元

在正能子空间，$Q_\alpha h_N^{-1/2}$ 的有界延拓生成 $M_{256}(\mathbb C)$，与能量谱投影对易。在固定 Clifford 基中，对 $h_N$ 的乘数空间作直积分，即可逐能量写为 $\mathcal F\otimes V_\lambda$，$Q_\alpha=\sqrt\lambda\,\Gamma_\alpha$。旋转分解为 $\mathcal F$ 上的标准作用乘 $V_\lambda$ 上的作用。逐纤维讨论只需旋转群可数稠密子群的不变性，即可对下文有限维矩阵恢复完整的旋转不变性。直积分的参考测度取一个支配所有谱测度的标量测度 $\nu$，零和 $E$ 若为原子则约定其 $\nu$ 质量为一。

记 $M_a(\lambda)$ 为 $A(a)W$ 的纤维列，对 $a$ 复线性。对每个非零复迷向量 $z$，即 $z^tz=0$，以及 $v\in L_z=\ker\gamma(z)$，有
\[
 \sqrt\lambda\,\Gamma(v) M_{zz^t}(\lambda)
 =\sqrt E\, M_{zz^t}(\lambda)\Gamma(v). \tag{3}
\]
$\lambda=0$ 时左边置零。确实，$[Q(v),A(zz^t)]=0$。插入半径截断，导数项在 $L^2$ 中由 $O(\|\alpha W\|_\tau/R)$ 控制。在任意有界能量带投影后让 $R\to\infty$ 即可，无须先假定 $A(a)W$ 在所有实超荷定义域中。约束参数可先取可数稠密集，再对有限维输入用连续性延拓。

利用 [Clifford 模的旋转分解](polarization.md#六级交换子的检出)，固定一个酉嵌入 $a\mapsto u_a$，将 $\mathcal U$ 认作 $\mathcal F=44\oplus84\oplus128$ 中的 44。取 Clifford 体积元 $P$ 的符号使其在 44、84 上为正，在 128 上为负。对 $z=e_1+i e_2$，$\Gamma(L_z)$ 将第一权提高 $1/2$，故杀死最高权二的 $u_{zz^t}$。八个独立的湮灭算符在不可约模中的共同核是一维（取相对的各向同性补并用外代数模型）。旋转和齐次性给出任意 $z$ 的同一结论。

从小能量空间到大能量空间写矩形列 $M'_a$。若 $\lambda>E$ 则 $M'_a=M_a$，若 $0<\lambda<E$ 则实 $a$ 上 $M'_a=M_a^*$ 并作复线性延拓。置
\[
 t=\frac{\min(E,\lambda)}{\max(E,\lambda)},\quad
 b=\sqrt t,\quad h=\sqrt{1-t},\quad
 s=\frac{b}{1+h},\quad
 \mathcal B_s=\frac1{(1+s^2)^8}\prod_{\alpha=1}^{16}(1+s\,\mathcal L_\alpha\mathcal R_\alpha).
\]
$\mathcal L_\alpha,\mathcal R_\alpha$ 分别表示左右乘以相应空间中的 $\Gamma_\alpha$。因子相互对易，$s<1$ 时可逆。整个乘积是旋转不变的，因为它是 $\exp((\operatorname{arctanh}s)\sum_\alpha\mathcal L_\alpha\mathcal R_\alpha)$ 的标量倍数。直接把左右乘法移过各因子可得
\[
 (\mathcal L_v-b\mathcal R_v)\mathcal B_s
   = h\,\mathcal B_{-s}\mathcal L_v .
\]
这里 $b=2s/(1+s^2)$。因此 (3) 等价于 $\mathcal B_s^{-1}M'_{zz^t}$ 的值域在上述共同核乘大能量乘数空间内。事实上存在一个与 $a$ 无关的矩形算符 $B$，满足
\[
 M'_a=\mathcal B_s(u_a\otimes B). \tag{4}
\]
为见独立性，对乘数指标取任意矩阵元。一个从 $\mathcal U$ 到 $\mathcal F$ 的线性映射若在每个 $zz^t$ 上均与 $u_{zz^t}$ 成比例，则其非 44 分量为零，因这些张量张成 $\mathcal U$。44 内对应的线性变换在每条这样的线上有一个特征值。该特征值随实旋转连续且取值有限，故恒定。逐矩阵元即得 (4)。$B$ 从小能量的整个空间映到大能量乘数空间，是 Hilbert–Schmidt 算符。它可在远离同能层的紧带上由有限运算取得可测代表。零能侧直接由 (3) 的伴随得到 $M_a^*=u_a\otimes B$（实 $a$），以下按 $t=0$ 的分支处理。此处没有要求零模存在或唯一。

## 乘数空间消去

以下 $A,B$ 作为下标指两个实张量方向，用 $B$ 单独表示 (4) 的矩形算符。定义
\[
 X=\frac1{\dim V}\operatorname{Tr}_{V_{\rm small}}(B^* B)
    \quad\text{作用于 }\mathcal F .
\]
这里 $V_{\rm small}=V$ 若 $\lambda>E$，否则为 $V_\lambda$。分母始终为原始输入的乘数维数，不对散射重数取平均。由协变性，$X$ 为旋转不变正矩阵。记
\[
 x_0=\tfrac1{256}\operatorname{Tr}X,\qquad
 x_{16}=\tfrac1{256}\operatorname{Tr}(PX),\qquad
 x_{44}=X|_{44}\quad\text{的标量值}.
\]
则 $|x_{16}|\le x_0$。按普通 Clifford 次数，
$X=x_0I+X_8+x_{16}P$。理由是旋转交换子代数由三个不可约直和项给出，维数三，含 $I,P$。若还有次数 $k\notin\{0,8,16\}$ 的非零不变量，右乘 $P$ 会产生另一个次数 $16-k$ 的独立不变量，矛盾。取次数分量与旋转对易。

设 $Z_{AB}=(\dim V)^{-1}\operatorname{Tr}_V M_A^* M_B$，作用于原始输入 $\mathcal F$。对 $I\subset\{1,\dots,16\}$ 令 $\Gamma_I$ 为按指标升序的乘积，$\mathcal C_i(D)=\Gamma_i D\Gamma_i$。置
\[
 \mathcal T_K(D)=
 \prod_{i\in K}\frac{s(1+\mathcal C_i)}{1+s^2}
 \prod_{i\notin K}\frac{1+s^2\mathcal C_i}{1+s^2}(D).
\]
在偶次单项式 $\Gamma_D$ 上，该映射在 $D\cap K\ne\varnothing$ 时为零，其余情形乘 $b^{|K|}h^{|D|}$。令 $U_{AB}=|u_A\rangle\langle u_B|$。有
\[
 \begin{aligned}
 Z_{AB}^{>}&=\sum_K\langle u_A,\Gamma_K u_B\rangle
               \mathcal T_K(X\Gamma_K^*),\\
 Z_{AB}^{<}&=\sum_K\operatorname{Tr}(X\Gamma_K)
               \mathcal T_K(U_{AB}\Gamma_K^*).
 \end{aligned} \tag{5}
\]
为核对系数，展开 (4) 得 $I$ 项为 $s^{|I|}\Gamma_I(u_a\otimes B)\Gamma_I^*/(1+s^2)^8$。乘积取两项 $I,J$，置 $K=I\triangle J$，$\Gamma_I^*\Gamma_J=\pm\Gamma_K$。将同一个符号用于 $\Gamma_J^*=\pm\Gamma_K^*\Gamma_I^*$ 后符号相消。若 $i\in K$，$i$ 在 $I,J$ 中只出现一次，故系数为 $s(1+\mathcal C_i)$。其余指标产生 $1+s^2\mathcal C_i$。在低侧，先乘 $M'_A(M'_B)^*$，故得到通常迹 $\operatorname{Tr}(X\Gamma_K)$。两个公式均只涉及偶 $K$。零能时 $Z_{AB}^{<}=\|B\|_{\rm HS}^2 U_{AB}/\dim V$，置 $x_0=\|B\|_{\rm HS}^2/(256\dim V)$ 即可。

取 (5) 的归一化标量迹。在高侧，$X\Gamma_K^*$ 仅 $X$ 的 $K$ 项产生标量。在低侧，要求 $U_{AB}$ 的 $K$ 项。用 $\Gamma_K^*=(-1)^{|K|/2}\Gamma_K$ 和 8、16 级为正号，两侧结果相同，
\[
 \frac{d\mu}{d\nu}
  =x_0+b^8(x_{44}-x_0-x_{16})+b^{16}x_{16}
  =(1-t^4)(x_0-t^4 x_{16})+t^4x_{44}. \tag{6}
\]
不能在近同能区域把 $x_0$ 当作响应密度。无条件有 $d\mu/d\nu\ge(1-t^4)^2x_0$。若 $x_{16}<0$，则还至少为 $(1-t^8)|x_{16}|$。本式与下一节的测度均在同能原子以外计算。

## 六级与十级的对易性

取 $a_i=e_i e_i^t-I_9/9$，以 $i$ 代替 $a_i$ 作下标。令 $D=U_{12}-U_{21}$，用 $D_k$ 记其普通 Clifford $k$ 级。这里 $D$ 仅有六级和十级，$D_{10}=P D_6\ne0$。具体地，对[同能推导](polarization.md#六级交换子的检出) 中的 $C=[B_1,B_2]$，有
\[
 (I+P)C/2=-36D,\qquad C=-72D_6.
\]
第一式用 $B_i|_{\text{对角}}=-2I+18|u_i\rangle\langle u_i|$、$\langle u_1,u_2\rangle=-1/9$，且在非对角和 84 上交换子为零。第二式用 $C$ 纯六级。

记 $Z=Z_{12}-Z_{21}$。在 (5) 的高能侧，矩阵元之差是 $-\operatorname{Tr}(\Gamma_KD)$。因此只有 $|K|=6,10$，并且在这两级它等于 $\operatorname{Tr}(\Gamma_K^* D)$。$\mathcal T_K$ 只保留 $X$ 中包含 $K$ 的单项式再删除 $K$。六、十级输出需 $X$ 的次数至少为 12，故只能取 $x_{16}P$。用 $\Gamma_K^*=-\Gamma_K$ 和 Clifford 基的常规迹范数平方 256，得到
\[
 Z_6^{>}=-256\,x_{16} b^{10}h^6 D_6,\qquad
 Z_{10}^{>}=-256\,x_{16} b^6 h^{10} D_{10}.
\]
在低能侧，$\mathcal T_K$ 只保留 $D$ 中含有 $K$ 的项再删除 $K$，$|K|$ 仅可取 $0,8,16$。要得到六、十级，只有 $K=\varnothing$。故
\[
 Z_6^{<}=256\,x_0 h^6 D_6,\qquad
 Z_{10}^{<}=256\,x_0 h^{10} D_{10}.
\]
这同时包括零能侧。

定义
\[
 d\beta=\begin{cases}
 (1-t)^3 x_0\,d\nu,&0\le\lambda<E,\\
 0,&\lambda=E,\\
 -t^5(1-t)^3x_{16}\,d\nu,&\lambda>E .
 \end{cases} \tag{7}
\]
由 (6) 立即得到 (2)，从而 (1) 两个积分绝对收敛。在同能层以外，六级谱测度就是 $256D_6\,d\beta$，十级则是 $256D_{10}(1-y)^2\,d\beta$。在同能层上，由[同能矩形列的四级分量](polarization.md#固定的四级分量) 可知只有两个四级相乘的交换子贡献六级，且无十级。具体地，至多二级的项之间在取本处所需的偶级时乘积至多四级，普通十五级彼此相乘至多二级。二级与四级混合项为二级矩阵与四级矩阵的交换子，仍是四级。于是
\[
 Z_6(E)=\frac4{81E^2}C=-\frac{32}{9E^2}D_6,\qquad Z_{10}(E)=0 .
\]
原实乘子 $A_{11},A_{22}$ 交换，故 $\int Z\,d\nu=0$。比较这两级即得 (1)。这一步只用二次型的交叉内积，未在直积分纤维上把实乘子的压缩当作可交换矩阵。

## 定量后果

对 $0<\eta<1$、$M>1+\eta$，记 $\mu_{\rm out}=\mu([0,\infty)\setminus\{E\})$。由 (1) 第一式和 (2)，
\[
 \mu\{\lambda\le ME,\ |1-y|\ge\eta\}
 \ge \frac1{72E^2}-(\eta+M^{-5})\mu_{\rm out}. \tag{8}
\]
所以若 $E^2\mu_{\rm out}$ 有界，无论秩如何变化，必有同尺度上界内、相对远离原本征值的整层外响应。它可以包括零态和散射，不能推出另一个正点本征值。

更一般地，假设沿一条质量窗序列 $\langle r^4\rangle_W=O(N^{10/3})$，这只是说明估计量级的额外条件。由 $\alpha^2\le(8/9)r^4$，取 $\eta=N^{-4/3-\delta}$、$M=N^{4/15+\delta}$，任意固定 $\delta>0$ 时，(8) 右边为 $(1/72-o(1))E^{-2}$。这给出 $O(N^{-11/15+\delta})$ 能量以下的响应。另有
\[
 \beta\{\lambda>E,\ x_{16}>0\}<0 ,
\]
因为 (1) 第一式严格为正，第二式的权在 $\lambda\ne E$ 处严格为正，故负部必非零，且由 (7) 它只能出现在这个集合。于是每个满足矩条件的正能原子都向更高能量有非零四极矩跃迁。两个和式本身不控制这个更高能量的谱型。
