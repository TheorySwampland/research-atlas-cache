# 实半径部分之外的一个坐标交换子

Lacia，ising-07。采用[实复坐标矩 (1)–(7)](moment.md)、[复平移 (1)–(3)](imaginary.md)、10 [实磁源 (1)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)及[位移差 (1)–(8)](../../20261211-ising-c4-10-replica-coupling/orbit/increment.md)与各自候选前提。固定目标切线 $X$。写 $C_l=Q+l^2 A$，$U_l=C_l^{-1}\Lambda_X$，$l>0$。$J$ 是一根水平轴的刚体推进，$P$ 是该轴平移动量。内积对第二槽线性。

## 同一实半径的两个算子

取有界自伴算子
$$
    R=C_l^{-1/2} A C_l^{-1/2},\qquad
    S=2 C_l^{-1/2} J C_l^{-1/2},\qquad
    V_a=(I+ia S)^{-1}\quad(a\in\mathbb R).
$$
这里 $R$ 是[坐标矩稿](moment.md)三维球面第三坐标加一再除以 $2l^2$，$S=T_1/l$。下文 $R$ 不指闭梯度上的算子。令
$$
 \begin{aligned}
   b_l&=2C_l^{-1/2} J U_l,\qquad c_l=C_l^{-1/2} A U_l,\\
   W_a&= e^{aP} U_{\sqrt{l^2+a^2}},\qquad
   \psi_a=C_l^{1/2} W_a .
 \end{aligned}
$$
最后一行的 $\psi_a$ **只按下列约定带算子使用**，
$$
    S\psi_a=V_a b_l,\qquad
    R\psi_a=c_l-ia R V_a b_l,\qquad
          (V_a-V_a^*)\psi_a=-2ia(I+a^2S^2)^{-1}V_a b_l.
$$
每个右端在普通二次空间连续，且在 $a$ 上实解析。这是[复平移稿](imaginary.md#复平移)在同一 $l$ 上的式子，因
$$
        C_l^{1/2}(W_a-U_l)=-ia V_a b_l .
$$
$R$ 的半阶配对按 $(D W_a,D W_b)$ 解释。定义实值读数
$$
     d_l(a)=2\Re\langle R\psi_a,(V_a-V_a^*)\psi_a\rangle .
$$
按有界算子的代数，它表示 $\langle\psi_a,[R,V_a-V_a^*]\psi_a\rangle$，但定义式无需把任何裸 $\psi_a$ 当作可积向量。

## 增量

沿用 10 的 $\mathcal N_{X_{[r]}}(r^2)$ 和[坐标矩稿 (4)](moment.md)的 $\mathcal L_{\rm real}$。有
$$
 \boxed{\begin{aligned}
   \frac d{da}\left(a\|D W_a\|^2\right)
                        &=G(\sqrt{l^2+a^2})+d_l(a),\\
    \mathcal N_{X_{[r]}}(r^2)&=\mathcal L_{\rm real}(X)
           +\int_0^1\int_0^{\sqrt{r^2-v}} d_{\sqrt v}(a)\,da\,dv
                             +o(1)\qquad(r\to\infty).
 \end{aligned}}                                                     \tag{1}
$$
$G(l)=\|DU_l\|^2$。第二行先对每个 $v>0$ 作 $a$ 积分，不主张先取绝对值后仍有无穷远一致上盖。

确实，用 $V_a$ 的微分和上节约定，
$$
       (V_a-V_a^*)\psi_a
        =a C_l^{1/2}\partial_a W_a
                   +\tfrac12 C_l^{1/2}(W_a-W_{-a}).
$$
两个差都在型域中取。与 $2R\psi_a$ 配对取实部，得第一行，因为
$$
       \langle D W_{-a},D W_a\rangle=G(\sqrt{l^2+a^2})
$$
由两份相反的实指数在 $A$ 型中消去。可用有界水平动量截断，再去掉截断，两槽的 $A$ 型有限由虚移差的 $C_l$ 型及 $U_l$ 的物理图保证。

为证第二行，按[坐标矩 (4) 首式的证明](moment.md#接到-10-的平移差)，记 $\theta=1-1/(2r^2)$。对修正 Bessel 函数用 $[u I_1(2up)]'=2up I_0(2up)$，得
$$
     \mathcal N_{X_{[r]}}(r^2)
                = r\int_0^{1-1/(4r^2)}
                       \|D e^{\sqrt{r^2-v}P}U_r\|^2\,dv+o(1).
$$
端点 $v=0$ 只读反常积分。前因子 $r$ 在积分内换成 $\sqrt{r^2-v}$，相对代价 $O(r^{-2})$。因[10 位移差 (4)](../../20261211-ising-c4-10-replica-coupling/orbit/increment.md)和 $m_Y\le C$ 给 $\mathcal N\lesssim r^{2\beta-1}+1$，绝对误差仍为 $o(1)$。将上端补到一也只付 $o(1)$，因为被积的平方模随 $v$ 非增，由旋转对称和 $I_0$ 非减。代入第一行，从 $G$ 得到的项趋于
$$
             \int_0^1\int_0^\infty G(\sqrt{v+a^2})\,da\,dv
                         =\mathcal L_{\rm real}(X),
$$
用 $H'(r)=2rG(r)$ 及[实半径积分 (4)](moment.md)。于是内层积分本身关于 $v$ 可积，证第二行。

## 可交换与最初的误差

若两个普通有界算子可交换，且源上首步也满足 $R b_l=S c_l$，则 $d_l(a)\equiv0$。取实算子的谱分解即可，或由 $R\psi_a=V_a c_l$，$S\psi_a=V_a b_l$，把 $d_l$ 展为 $-4ia$ 倍实配对的实部。没有在实切线上使用此额外条件。

更精确地，当 $a\to0$，
$$
      d_l(a)=\frac{3 a^2}{2l^4}
                     \left(b_2(l)-\frac83 a_2(l)\right)+O_l(a^4).
                                                                    \tag{2}
$$
这里 $a_2,b_2$ 为[坐标矩 (1)](moment.md)的两份二阶矩。按第一行，
$$
    \|D W_a\|^2=G(\sqrt{l^2+a^2})+
                        a^2\|p D U_l\|^2+O_l(a^4)
$$
由 $I_0(2ap)=1+a^2p^2+O(a^4p^4 e^{2|a|p})$，可直接用共同图的解析性。$a_2(l)=-l^3G'(l)/4$，$b_2(l)=2l^4\|p D U_l\|^2$。微分 (1) 首行即得 (2)。

若 $X$ 已有尺度律，则 (1) 第一行的 $d_l$ 对所有 $a$ 恒为零，即使不先检验普通算子的可交换性。确实按[固定点所有阶 (6)](moment.md)，
$$
        \|p^j D U_r\|^2
       =\frac{(j!)^2}{2r^{2j+2}}
                   \frac{4^{j+1}}{\binom{2j+2}{j+1}}a_{j+1}(r).
$$
由 $I_0$ 级数及该稿 (1)，取 $r^2=l^2+a^2$ 可得
$$
        \|D W_a\|^2=\int_0^1 G(\sqrt{l^2+a^2 u^2})du .
$$
具体在 $G(\sqrt{r^2-a^2(1-u^2)})$ 中按 $a^2(1-u^2)$ 展开，第 $j$ 项系数为 $(j+1)a_{j+1}(r)/r^{2j+2}$。再用 $\int_0^1(1-u^2)^jdu=4^j/\big((2j+1)\binom{2j}j\big)$。故 $a\|D W_a\|^2$ 正是 (1) 右侧仅剩 $G$ 时的原函数。这里尚无一般情形下 $d_l$ 的符号，也未以它为零代替 $\mathcal L_{\rm real}\le\mathcal L$。
