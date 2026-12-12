# 横向能量的支撑投影及相应的楔代数

固定一条实际磁切线。采用 08 的[增广楔代数](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[剖面与对偶 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)，由 02 的[逐切线换元](../../20261211-ising-c4-02-entropy/balance/ward.md)和[轨道窗 (1)](../../20261211-ising-c4-02-entropy/review/orbit.md)送到所选切线。上游为候选。这里要求的是代数上的光面位移。只知闭实空间上的包含不够，参见 02 的[楔实空间反例](../../20261211-ising-c4-02-entropy/phase/intersection.md)。

沿用 $2du\,dv-dy^2$，$W=\{u<0,\ v>0\}$，$M=\mathcal M(W)$，$\Omega$ 是真空。写 $M_f=V_f M V_f^*$，$V_f=e^{iH_f}$。在 $b>0$ 部分，
$$
       H_f=b\,p(f),\qquad p(f)=\int f(Y+x)\,\mu(dx).
$$
这里 $p$ 是**加回横质心**的交换概率，$\int y\,p(dy)=Y$，$\int (y-Y)^2\,p(dy)=\Lambda^2$。其余只有真空，因单根非零零射线在可分空间无谱且真空唯一。下文的有界连续剖面可用光滑逼近。允许二次增长时须有 $\mu(x^2)=\Lambda^2$ 的识别。

## 定理

给定闭集 $F\subset\mathbb R$。选一份有界连续 $g\ge0$，零集恰为 $F$。$g$ 也可取至多二次增长的连续函数。记
$$
 \begin{split}
   P_F&=|\Omega\rangle\langle\Omega|
           +\mathbf1_{\{b>0,\ p(F)=1\}},\\
   N_F&=\{A\in M:\operatorname{Ad}V_{tg}(A)=A
                                  \text{ 对所有 }t\in\mathbb R\}.
 \end{split}
$$
则有
$$
 \boxed{\begin{aligned}
     N_F
       &=\{A\in M: V_f A=A V_f
            \text{ 对所有在 }F\text{ 取零的实有界连续 }f\}\\
       &=\bigcap_{t\ge0} \mathcal M(W_{tg}),\\
     \overline{N_F\Omega}
       &=P_F\mathcal H,\qquad
       \overline{(N_F)_{\rm sa}\Omega}^{\,\mathbb R}
                                    =P_F K(W).
 \end{aligned}}                                                       \tag{1}
$$
$K(W)$ 是 $M$ 自伴元真空波的闭实空间。并有保真空态的正规条件期望 $E_F:M\to N_F$，
$$
 \boxed{\quad
    E_F(A)\Omega=P_F A\Omega,\qquad
       E_F E_{F'}=E_{F\cap F'} .
 \quad}                                                               \tag{2}
$$
因此 $P_F$ 真正来自代数。在 (1) 第二行的交内取闭实空间并不需要先假定取交与闭包可交换。

## 正向平均

标量联合谱给 $P_F=\mathbf1_{\{0\}}(H_g)$。若 $A\in M$ 且 $P_F A\Omega=A\Omega$，则对所有 $t>0$，
$$
     \operatorname{Ad}V_{tg}(A)\in M,\qquad
     \operatorname{Ad}V_{tg}(A)\Omega=A\Omega .
$$
真空分离给两算子相等，再由群律得负向。该推理也适用于任一非负实连续 $f$，只要在 $F$ 取零。正负部分及强交换给 (1) 首行，并允许至多二次增长的实连续 $f$。反过来，首行取一份有界 $g_0$，零集恰是 $F$，即可推出 $P_F A\Omega=A\Omega$。

对任意 $A\in M$，有界平均
$$
           \frac{1}{T}\int_0^T\operatorname{Ad}V_{tg}(A)\,dt
$$
位于 $M$。作用于真空及取伴随后作用于真空都按谱定理强收敛，极限各为 $P_F A\Omega$ 和 $P_F A^*\Omega$。同一结论在 $M'\Omega$ 成立，因为正向的算子均在 $M$ 中。利用一致范数界及该集稠密得强星极限 $E_F(A)$。上段证其在 $N_F$ 内。平均保持正性和单位，且为 $N_F$ 双模映射，固定 $N_F$ 上每一元。若有界正递增列或网 $A_i\uparrow A$，在 $M$ 内 $E_F(A)-\sup_i E_F(A_i)$ 非负且真空期望为零，故为零。这证正规性。由 $P_F P_{F'}=P_{F\cap F'}$ 及真空分离得 (2)。用 $M\Omega$ 的稠密性和自伴元上的同一构造即得 (1) 末行。

## 交代数的反向包含

显然 $N_F$ 包含于交。若 $A$ 在交中，置 $\xi=A\Omega$。记 $e^{isB}$ 为楔的模推进，即 $B=-\log\Delta_M/(2\pi)$，$e^{isB}H_g e^{-isB}=e^sH_g$。每个 $t>0$，$V_{-tg} A V_{tg}\in M$，故
$$
       \|e^{-\pi B}V_{-tg}\xi\|\le\|A\|.
$$
对任意 $L>0$，
$$
       \|\mathbf1_{B<-L} V_{-tg}\xi\|\le e^{-\pi L}\|A\| .           \tag{3}
$$
另一方面，在 $H_g>0$ 上，对 $B$ 的谱，每个固定 $L$ 都有
$$
        \|\mathbf1_{B\ge-L} V_{-tg}(1-P_F)\xi\|\longrightarrow0
                                      \qquad(t\to\infty).             \tag{4}
$$
可直接看特征函数。$V_{tg}e^{is B/t}V_{-tg}=\exp[-it(e^{s/t}-1)H_g]e^{isB/t}$ 强趋 $e^{-isH_g}$。故 $B/t$ 在 $V_{-tg}(1-P_F)\xi$ 上的有限谱测度弱收敛到 $-H_g$ 在 $(1-P_F)\xi$ 上的测度。取任意 $\epsilon>0$ 先以闭集 $[-\epsilon,\infty)$ 控制上极限，再送 $\epsilon\downarrow0$，得到 (4)。$P_F$ 与 $B$ 强对易，故 (3) 对 $(1-P_F)\xi$ 也成立。于是 $\|(1-P_F)\xi\|\le e^{-\pi L}\|A\|$ 对全部 $L$ 成立，证毕。

## 几何范围

若 $F$ 为有界非空闭集，可取 $g(y)=\operatorname{dist}(y,F)^2$。则对每个 $t>0$，
$$
        W_{tg}\subset
          \{-1/(2t)<u<0,\quad v>t\operatorname{dist}(y,F)^2\}.
                                                                    \tag{5}
$$
由剖面域的上确界公式，先取任意大的横坐标，再取自身横坐标即得。该域在 $v$ 上无上界。故 (1) 不能直接改成有限纵向区域的交。若 $F$ 是闭的 Lebesgue 零集，则 $N_F$ 仅含标量。事实上，内部概率与横质心 $Y$ 作张量分离，每一内部谱点处都有
$$
                     \int p(F)\,dY=|F|=0 .
$$
这用到的是加回质心后整个位置的边际，而非仅用质心的连续谱。

就目前的判据而言，[二点邻域 (1)](../midpoint/tube.md)要求一份连续的长度与权重范围及趋零的正宽度。即便 $P_F$ 对每一对固定横点都只有真空，也还不能断言那个邻域有足够快的质量衰减。
