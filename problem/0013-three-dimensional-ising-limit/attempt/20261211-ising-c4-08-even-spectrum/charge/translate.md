# 真长度前沿上的单向质量平移

Lacia，ising-c2-08。固定题定三维临界最近邻 Ising 的一条实际切线，同一增广网，内部正质量空间 $\mathcal K$。采用 02 [单支普通极限 (1)](../../20261211-ising-c4-02-entropy/outgoing/length.md)、t16v [有号质量 (3)](../../20261211-tangent-uniqueness/shell/arrival/cone.md#只在消去长度之后取标准项)、02 [质量坐标与支撑 (5)](../../20261211-ising-c4-02-entropy/ray/speed.md#带符号的质量轴)、[内部型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)及各自候选前提。保留真长度在奇扇区的识别，非真空零质量排除同 07 [能量稿](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。无需整锥真空分离或模期望有限。02 [单轴光荷 (1)](../../20261211-ising-c4-02-entropy/outgoing/axis.md)给外变量四相位直和的投影极限。本页只在内部空间，目标是普通波的质量一阶图与强极限中的右移半群。

## 两个方向合用

用 $M$ 表内部质量，$\Lambda$ 为真长度。取未来和过去整锥标准部分投影 $\Pi_+,\Pi_-$，一般不将两者认同。取 t16v 稿的有号表示
$$
 (\mathcal B v)(m)=
 \begin{cases}
       (\Pi_+v)(m),&m>0,\\
       -(C_+\Pi_+ C_W v)(-m),&m<0 .
 \end{cases}
$$
正负半轴各自是相应投影像到 $L^2(dm;\mathcal N_+)$ 的酉坐标。用 $\mathscr F h(u)=(2\pi)^{-1/2}\int e^{ium}h(m)dm$，$T_b=\mathscr F^* b(u)\mathscr F$。记 $W_t=\mathcal B^*e^{-itm}$。对 $v_+,v_-\in\mathcal K$ 令
$$
      y_t=e^{-itM}v_++e^{itM}v_-,
       \qquad
      h=\mathbf1_{m>0}\mathcal Bv_+
                     +\mathbf1_{m<0}\mathcal Bv_- .
$$
则有
$$
 \boxed{\qquad
       \|b(\Lambda-t)y_t-W_t T_b h\|\longrightarrow0 .
    \qquad}                                                         \tag{1}
$$
此处 $t\to+\infty$，$b$ 取任意有界连续函数，在 $-\infty$ 趋零。也允许有限个跳点。若取 $v_\pm\in\Pi_\pm\mathcal K$，可免去负无穷端条件。

说明证明。对任何固定 $k,l$，$\langle W_t k,W_t l\rangle\to\langle k,l\rangle$。同号项直接相等，异号有 $e^{\pm 2itM}$；其中至少一槽在标准部分，交叉质量测度绝对连续且总变差有限，故趋零。相同理由给 $\langle W_t k,y_t\rangle\to\langle k,h\rangle$，无需 $y_t$ 本身有绝对连续质量。

令 $b=\mathbf1_{u>\ell}$。$W_t T_b h$ **精确支在** $\Lambda>t+\ell$，因为 $\Lambda\le t+\ell$ 的任一测试 $w$ 给 $\mathscr F\mathcal B w$ 支在 $u\le t+\ell$，而 $\mathscr F(e^{-itm}T_b h)$ 支在其外。先取一支，02 单支普通极限给截后平方范数趋于 $\|T_b h\|^2$。负半轴时 $C_+$ 的反酉作用将 Fourier 号取共轭，所得范数正是过去支的读数。结合精确支撑及刚才的交叉配对，有 (1)。再相加得两支；这一步没有从两份单支范数直接猜测交叉项。

由差得到所有有限区间。正无穷处的尾按 02 单支式先取 $\ell$ 大再取时间极限，负无穷处用 $b$ 的小量。若 $v_\pm\in\Pi_\pm\mathcal K$，有 $y_t=W_t h$，故负侧尾也可由补集取得。通过阶梯逼近得所述版本。

## 质量一阶图没有遗失

设 $v_\pm\in\operatorname{Dom}M$。令 $b$ 为有界 $C^1$ 函数，一阶导数有界。若不限定 $v_\pm$ 在各自的标准部分，要求 $b,b'$ 在 $-\infty$ 同趋零。则
$$
 \boxed{\quad
   \|(1+M^2)^{1/2}\big(b(\Lambda-t)y_t-W_t T_b h\big)\|
                                                  \longrightarrow0 .
    \quad}                                                          \tag{2}
$$
特别有
$$
     \lim_{L\to\infty}\limsup_{t\to\infty}
              \|\mathbf1_{M>L}M b(\Lambda-t)y_t\|=0 .
$$
这里只说固定输入及该类窗。锐截断不在 (2) 的窗类内。

先取 $b$ 实，$v_\pm\in\operatorname{Dom} M^2$。记 $b_t=b(\Lambda-t)$，$k=T_b h$。内部径向双重对易子给
$$
    \|M b_t y_t\|^2
        =\Re\langle M^2 y_t,b_t^2 y_t\rangle+\|b'(\Lambda-t)y_t\|^2 .
$$
由[点源配对](../screen/source.md#两种参数的交换子)及长度零点排除，可从内紧支光滑窗逼近。具体先在零与无穷端外取常值延拓，导数一致有界，零端可保留 $b_t(0)$，再光滑逼近。对差用同一式，按普通支配收敛及 $M$ 闭性即可。由 (1) 和两支配对的证明，右边趋于
$$
        \Re\langle m^2h,T_{b^2} h\rangle+\|T_{b'}h\|^2
                               =\|m k\|^2 .
$$
末式按 Fourier 在 $u$ 上取一次弱导数。$M W_t k=W_t |m|k$ 的范数极限也是 $\|mk\|$。还须核对交叉。先将 $k$ 截在 $|m|\le B$，可把两次 $M$ 都移到 $W_t k$ 上，用 (1) 求极限。去截断用 $\|M W_t(1-\mathbf1_{|m|\le B})k\|\le\sqrt2\|\mathbf1_{|m|>B}|m|k\|$ 及已得的统一质量图界，故交叉趋于同一平方。得 (2)。复窗分成实、虚两份。最后用质量图中径向乘子的共同上盖和 $T_b$ 在 $m$ 的一阶图中有界，从 $\operatorname{Dom}M^2$ 延拓到 $\operatorname{Dom}M$。末行由 (2) 和右侧固定波的质量尾得出。

## 一次普通时间的极限

记 $\mathcal I v=(\Pi_+ v)(m)$ 为未来半轴坐标，$\mathcal I^*$ 将该坐标嵌回 $\mathcal K$。对 $q\ge0$ 取半轴等距右移
$$
        (\tau_q F)(m)=\mathbf1_{m>q} F(m-q),\qquad
               \mathcal S_q=\mathcal I^*\tau_q\mathcal I .
$$
若 $b$ 满足 (1) 的负无穷端条件，且 $T_b$ 保持正质量半轴，则
$$
     \boxed{\qquad
     \underset{t\to\infty}{\operatorname{s-lim}}\,
                 e^{itM} b(\Lambda-t)e^{-itM}
                 =\mathcal I^* T_b|_{m>0}\mathcal I .
      \qquad}                                                       \tag{3}
$$
这里右侧先将半轴波在负半轴补零。若另满足 (2) 的条件，在质量一阶图上同样强收敛。由 (1)–(2) 只取第一支，此时 $T_b h$ 没有负轴分量，外侧的 $e^{itM}$ 完全消去 $W_t$ 的振荡。

特别若 $b(u)=\int_0^\infty e^{iqu}\chi(q)dq$，$\chi\in L^1$，有
$$
        \lim_{t\to\infty} e^{itM} b(\Lambda-t)e^{-itM}
                        =\int_0^\infty\chi(q)\mathcal S_q\,dq .
$$
取第一矩绝对可积就有质量图版本。$\mathcal S_q$ 在标准部分是纯等距半群，初始投影为 $\Pi_+$，终投影为 $\mathbf1_{M>q}\Pi_+$。若输入属于未来标准部分，可直接在 (3) 取 $b(u)=e^{iqu}$，而不需光滑积分。一般输入可在完成时间极限后以近似单位恢复 $\mathcal S_q$。本页没有将非标准输入上的裸平移相位认作强收敛。

下页[单个 Cayley 相位](cayley.md)用这条半群检验标准磁比例以及模群是否保持单磁列。
