# 一次齐次的标记导数给出向内荷

这是[计数导数](leibniz.md#一阶的算子实现)的一条抽象转换引理。需要有模反射及推进协变，单独的乘积范数不等式不够。以下在给定标准楔 $\mathcal N,\Omega$ 上，$J,\Delta$ 是模共轭与模算子，$B_0=-(2\pi)^{-1}\log\Delta$，$U_s=e^{isB_0}$，$\beta_s=\operatorname{Ad}U_s$。$b$ 是非负向内光向平移，$b\Omega=0$，$U_s b U_s^*=e^s b$。算子光滑指对 $b$ 的平移共轭有全部范数导数。

## 假设与结论

设 $Q$ 非负自伴，$Q\le b$ 且与 $b$ 强交换。另有 Hilbert 空间 $\mathcal K$、$\mathcal N,\mathcal N'$ 的两份交换正规幺表示 $\pi,\pi'$、反酉对合 $J_*$ 和强连续酉群 $W_s=e^{isB_*}$，满足
$$
 \begin{gathered}
       J_* W_s=W_sJ_*,\qquad
       J_*\pi(A)J_*=\pi'(JAJ),\\
       W_s\pi(A)W_s^*=\pi(\beta_s(A)),\qquad
       W_s\pi'(C)W_s^*=\pi'(\beta_s(C)).
 \end{gathered}                                                       \tag{1}
$$
设线性映射 $\delta:\operatorname{Dom}\sqrt b\to\mathcal K$ 满足
$$
 \begin{gathered}
     \|\delta\xi\|^2=\|\sqrt Q\,\xi\|^2,\qquad
     J_*\delta\xi=\delta J\xi,\qquad
     W_s\delta\xi=e^{s/2}\delta U_s\xi,\\
          \delta(AC\Omega)=\pi(A)\delta(C\Omega)+\pi'(C)\delta(A\Omega)
 \end{gathered}                                                       \tag{2}
$$
其中 $A\in\mathcal N,C\in\mathcal N'$ 取任意光滑元。假设 $JbJ=b$。则
$$
                 \boxed{\quad e^{itQ}\mathcal N e^{-itQ}
                           \subset\mathcal N\qquad(t\ge0).\quad}     \tag{3}
$$

## 两侧酉的模相位

先取光滑楔酉 $A$，且对推进整解析，在每个闭水平条带内其复推进的算子范数和各阶 $b$ 对易子范数在实部的紧段上有界。以下只需取光滑自伴元的推进 Gaussian 卷积的酉指数及这类解析元组成的自伴矩阵的酉指数。卷积后对易子范数用 $b$ 的推进缩放和 Gaussian 可积性控制。指数由幂级数得到。对右侧酉 $C$ 同样。置
$$
         \eta_A=\pi(A^*)\delta(A\Omega),\qquad
         \eta_C=\pi'(C^*)\delta(C\Omega),\qquad
         S_*=J_* e^{-\pi B_*}.
$$
$J_* W_s=W_s J_*$ 给 $S_*^*=J_* e^{\pi B_*}$，星号为反线性伴随。要证
$$
                          S_*\eta_A=i\eta_A,\qquad
                          S_*^*\eta_C=-i\eta_C.                     \tag{4}
$$

由 (1)–(2)，
$$
          W_s\eta_A=e^{s/2}\pi(\beta_s(A^*))
                                      \delta(\beta_s(A)\Omega).
$$
右侧沿闭条带到 $s=i\pi$ 解析。最后一项由 $\delta$ 对 $\sqrt b$ 图范数连续及复推进的 $b$ 对易子上盖得出，必要时可先对 $b$ 作有界谱截断检验图解析性。压到 $B_*$ 任意有界谱带再用解析唯一性，得 $\eta_A\in\operatorname{Dom}e^{-\pi B_*}$，值为右端的 $i\pi$ 值。令
$$
                  C_A=J\beta_{i\pi}(A^*)J\in\mathcal N'.
$$
因 $\beta_{i\pi}(A^*)\Omega=\Delta^{1/2} A^*\Omega=J A\Omega$，有 $C_A\Omega=A\Omega$，同样 $J\beta_{i\pi}(A)\Omega=A^*\Omega$。$C_A$ 仍光滑。反酉性给
$$
                 S_*\eta_A=-i\,\pi'(C_A)\delta(A^*\Omega).
$$
但 $A^*C_A\Omega=\Omega$，用 (2) 及 $\delta\Omega=0$ 即得 (4) 第一式。右楔用 $s=-i\pi$ 和 $A_C=J\beta_{-i\pi}(C^*)J$，相位相反，得第二式。

故 $e^{i\pi/4}\eta_A$ 和 $e^{-i\pi/4}\eta_C$ 分别由 $S_*$ 和 $S_*^*$ 固定，两者内积为实数。于是 $\Re\langle\eta_A,\eta_C\rangle=0$。对 (2) 第二行的范数平方展开，交叉项实部由两表示交换恰为该实部。记 $E(\xi)=\|\sqrt Q\xi\|^2$，即得
$$
                       E(AC\Omega)=E(A\Omega)+E(C\Omega).           \tag{5}
$$

## 放大后读出非酉方向

只在酉上有 (5) 还需传到一般矩阵元。在两侧各加一份二阶矩阵，作用于 $\mathbb C^2\otimes\mathbb C^2$ 的第一和第二因子。取辅助真空
$$
               \Omega_\epsilon=\sqrt{1-\epsilon}\,e_2\otimes e_2
                           +\sqrt{\epsilon}\, e_1\otimes e_1,
                          \qquad 0<\epsilon<1 .
$$
两边互为交换子，辅助真空标准。扩大后的 $\delta,Q,b$ 分别为原映射或算子张量单位，$\pi,\pi'$ 分别张量相应侧的矩阵作用。$W_s,J_*$ 分别张量辅助标准对的模推进和模共轭。则 (1)–(2) 在扩大后保持。对 (2) 最后一式，简单张量时每项多出同一个辅助矩阵积作用在 $\Omega_\epsilon$ 的向量，线性展开即可。有限矩阵中的复推进在每个固定 $\epsilon>0$ 都有界到所需的条带段，故 (5) 对扩大后的相应酉成立。

固定左侧 $A$ 如上，只给右侧加非平凡矩阵作用。任取解析光滑的右算子 $D$，在物理右楔和第二个辅助矩阵上取
$$
                  C(t)=\exp t
                       \begin{pmatrix}0&D\\-D^*&0\end{pmatrix}.
$$
它对实 $t$ 是酉。由 (5)，令 $\epsilon\downarrow0$ 后得到同一能量式以第二列为输入。此极限只作用在已经得到的 (5) 中，三份能量由固定的 $\sqrt Q$ 图向量和有限矩阵分量给出，不要求辅助模群的一致界。记
$$
                      L_A=A^* Q A-Q\qquad\text{于 }\operatorname{Dom} b .
$$
列展开的上项为 $tD+O(t^3)$，下项为 $1-t^2D^*D/2+O(t^4)$，在 $b$ 一阶图上成立。比较 $t^2$ 系数，
$$
           \langle D\Omega,L_A D\Omega\rangle
                       =\Re\langle\Omega,L_A D^*D\Omega\rangle .
                                                                    \tag{6}
$$
对任意解析光滑的右自伴元 $H$，在原 (5) 用 $C=e^{itH}$ 比较一次项，得到 $\Im\langle\Omega,L_A H\Omega\rangle=0$。于是 (6) 右边可去掉实部。极化得对这类任意右 $C,D$，
$$
          \langle C\Omega,L_A D\Omega\rangle
           =\langle\Omega,L_A C^*D\Omega\rangle
           =\langle C\Omega,D L_A\Omega\rangle .
$$
最后一步用刚证得的右侧泛函在自伴元上为实，先取 $D^* C$ 再共轭，并用 $L_A$ 的对称性。右侧解析光滑向量稠密，由单侧光滑化和 Gaussian 推进逼近。故 $L_A D\Omega=D L_A\Omega$。左乘 $A$ 并用 $AD=DA,\ Q\Omega=0$，得到
$$
                       Q A D\Omega=A QD\Omega+D QA\Omega .         \tag{7}
$$

先取 $A=e^{itX}$，对 $t=0$ 求导并线性展开，得到任意解析光滑左 $X$ 替代 $A$ 的 (7)。两个光滑元各自在本楔中作趋于单位的 Gaussian 推进卷积，算子及一次 $b$ 对易子强收敛，范数一致有界。因此所有乘积真空向量在 $b$ 图上收敛，$Q\le b$ 且强交换即可传递 (7) 到所有光滑输入。应用[由导数指数化 (1)–(2)](exponent.md) 得 (3)。

本引理只把保真空、相反楔、一次齐次的导数数据转成向内性。没有假定 $\pi,\pi'$ 的联合表示等于原空间表示，亦未用它们之间存在有界局域交织者。
