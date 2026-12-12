# 异侧磁点与线段中点

本页使用[真面换算 (1)](plane.md)、[线段公式 (1)](../shellflux/segment.md)及 02 的[磁权概率](../../20261211-ising-c4-02-entropy/weight.md)、[标量波 (1)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)、[Mellin 公式 (2)](../../20261211-ising-c4-02-entropy/mellin.md)。均按候选输入。与 07 的[同侧配对](../../20261211-ising-c4-07-radial-comparison/wave/pair.md)不同，这里取切口两侧各一枚磁点，读配对的虚部。这样没有同侧点波在大 Mellin 频率上的临界发散。

## 结论

取任意磁权概率 $\mu$，即在单位轴距二点为一的实际切线集上，对所有 $r>0$ 和连续 $f$ 满足
$$
       \int K_X(r)\,f(\sigma_{\log r}X)\,d\mu(X)
                           =r^{-2d}\int f\,d\mu .
$$
这里 $K_X$ 是磁二点，$1/2<d<3/4$，置 $\delta=d-1/2$。令 $D(\xi)\in[0,1]$ 为 02 的 Mellin 损失函数，采用下文所述增广网。定义实函数
$$
 \begin{split}
  P(w)&=\frac{[w(1-w)]^{(1-\delta)/2}}{2\Gamma(\delta)}
       \int_\mathbb R e^{(i\xi/2)\log(w/(1-w))}
        \left|\Gamma\!\left(\frac{1+\delta-i\xi}{2}\right)\right|^2
                     D(\xi)\,\frac{d\xi}{2\pi},
                         \qquad 0<w<1 .
 \end{split}                                                        \tag{1}
$$
取 06 的[线段缺陷 (1)–(2)](../../20261211-c4-06-exterior-response/filter/segment.md) $\Lambda_{X,a}(r,\ell)$，即 $\Delta$ 作用于半空间逆质量迹与两枚磁点的分布配对后，扣去带磁接触参数 $a$ 的迹配对。则在线段**内部**有分布等式
$$
 \boxed{\quad
           \int r\,\Lambda_{X,a}(r,rw)\,d\mu(X)
                         =-r^{-2d}P''(w),
              \qquad r>0,\quad 0<w<1.
       \quad}                                                       \tag{2}
$$
右侧给出平均后的解析代表。此处对任意 $a$ 均成立，不对单枚切线预设有密度或点值。若 $\operatorname{supp}\mu$ 中有一枚切线不以 $d$ 伸缩协变，则
$$
                     P(1/2)>0,\qquad -P''(1/2)>0 .                 \tag{3}
$$
因此若能在每份这样的平均下证明中点非正，即能迫使所有这些概率支撑上的切线各有尺度律。本页没有证明该符号，亦没有证明这些支撑覆盖全部切线。

## 单向支撑与涂抹

采用 02 标量波稿，而在每条切线上用 [08 的内菱形增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)及其[逐纤维二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)。理由如下。

* 增广网与磁场网有同一楔的推进及实空间数据。其截锥包含同区域内的局域磁窗。区域由紧含的小菱形生成，故参考实截锥空间的实磁窗仍落入实际的实截锥。单磁波参考空间和点波的 Gram 式只使用加权的二点，未对增广算子作加权相关函数的幂律假设。
* 直积分的几何伸缩乘以磁权密度平方根，如 02 标量波稿 (1)–(2)。这是中心正函数，逐纤维实子空间和模图的换元保持。于是同一条带比较给单向长度支撑 (5)、伸缩交织 (6)。记 $\mathcal L$ 为从参考长度到实际内部空间的等距嵌入，$Q_0$ 为参考抛物线，$Q$ 为真实抛物线，$J$ 为参考磁场质量嵌入。有 $J^*QJ\le Q_0$ 按型。
* 若 $D=0$ 几乎处处，02 的 Mellin 公式 (2) 给参考波上的二次型相等。因此[虚时点波稿 (1)](../../20261211-ising-c4-02-entropy/charge.md)在增广网上的 $k(s)$ 为 $-p/s$。磁场网的 $k$ 至多为此值，因为真空 Tomita 图包含给出第一图投影块的序，再用该稿的对数预解积分。磁场网的极限又非负，故取零，按[轴投影等号](../../20261211-ising-c4-02-entropy/axis.md)得整个支撑以 $d$ 伸缩协变。此比较也见 [02 的增广网说明](../../20261211-ising-c4-02-entropy/loss/application.md#条件结论)。

对实时间与空间光滑紧支涂抹的单场真空波，参考 $Q_0$ 的型有限。由标量稿 (4) 可把 $Q_0$ 送回坐标上的一次微分加乘法，作用在测试上仍为 Schwartz 测试。也可先加正虚时再用该公式，将点波涂抹后去阻尼，在图范数中收敛。因而这些波在加权直积分上均有 $Q$ 型上盖。$0\le H_{g_R}\le Q$ 及位置测度的二阶矩公式给相应的横向截断型收敛。在切口的紧段内上盖一致。两时刻的一般紧支光滑测试可先作乘积展开，因参考波只花固定阶半范数，迅降系数足以求和。故可先把[真面稿 (2)](plane.md)对 $X$ 积分，再在时间磨光不变时送 $R\to\infty$。真面稿末节允许随后去掉时间磨光。

## 两个时刻的解析边值

切口为 $c$。右、左两点的空间坐标为 $(x_1,y_1),(x_2,y_2)$。写
$$
       s=x_1-c>0,\quad t=c-x_2>0,\quad L=s+t,\quad
       r^2=L^2+(y_1-y_2)^2,\quad w=t/L .
$$
下文的 $t$ 为左侧距离。先用 02 标量波的旧坐标 $u=t_{\rm phys}-x,\ v=t_{\rm phys}+x$，$4ab=M^2+k^2$。在这个坐标中记模差为 $Q^{\rm old}$，物理坐标 $2du\,dv-dy^2$ 下的 $Q$ 为 $\sqrt2 Q^{\rm old}$。这是因为位移 $v\mapsto v+y^2$ 在旧坐标中移动 $\sqrt2 y^2$。平移至 $c=0$ 算一次即可。

两点都加正虚时间 $\epsilon>0$。按 02 的标量波范数，$c_d^2=2^{1-2d}/(\sqrt\pi\,\Gamma(\delta)\Gamma(d))$。写
$$
 z_1=\epsilon+i s,\qquad z_2=\epsilon+i t,\qquad
       \Psi(\xi)=\left|\Gamma\!\left(\frac{1+\delta-i\xi}{2}\right)\right|^2
                       D(\xi).
$$
左端在内积的第一槽，故两个 $z$ 的虚部同号。右减左的横坐标差记为 $y$。 在参考模差减真实模差的配对中，两份外变量 $bY^2$ 相消。余下为
$$
 \begin{split}
  \mathcal E_\epsilon^{\rm old}
    &=c_d^2\int_0^\infty db\int_\mathbb R dk\
         e^{-(2\epsilon-iL)b-iky-(z_1+z_2)k^2/(4b)}
                    (4b)^{\delta-1}(z_1z_2)^{(1-\delta)/2}\\
    &\hspace{32mm}\cdot
            \int_{\mathbb R} e^{(i\xi/2)(\log z_2-\log z_1)}
                            \Psi(\xi)\,\frac{d\xi}{2\pi}.
 \end{split}                                                        \tag{4}
$$
幂次取右半平面的支。具体地，质量波 $M^{d-1}e^{-z_i M^2/(4b)}$ 经参考长度变换后，按 02 Mellin 稿 (2) 的积分为
$$
       2^{\delta}\left(\frac{z_i}{4b}\right)^{(1-\delta-i\xi)/2}
                  2^{-\delta-i\xi}
                   \Gamma\!\left(\frac{1+\delta-i\xi}{2}\right).
$$
相位 $2^{-i\xi}$ 在配对中消失。按第一槽共轭线性计算时须先把左端的输入参数写成 $\bar z_2$。$D$ 偶，因为真实长度、参考长度与磁嵌入尊重楔反酉，实的幂波在 $\xi\mapsto-\xi$ 下共轭。亦可由实长度读数的极化得同一偶性。

先积 $k$ 得 $2\sqrt{\pi b/(z_1+z_2)}\,e^{-by^2/(z_1+z_2)}$，再积 $b$ 给 $\Gamma(d)(z_1+z_2)^d/(4\epsilon^2+r^2)^d$。因 $\delta=d-1/2$，得
$$
    \mathcal E_\epsilon^{\rm old}
       = \frac{(z_1+z_2)^\delta(z_1 z_2)^{(1-\delta)/2}}
                     {2\Gamma(\delta)(4\epsilon^2+r^2)^d}
                 \int e^{(i\xi/2)(\log z_2-\log z_1)}
                                    \Psi(\xi)\,\frac{d\xi}{2\pi}.
$$
分子两幂按各因子的对数相加，未在负实轴另选乘积支。于是
$$
           \lim_{\epsilon\downarrow0}\mathcal E_\epsilon^{\rm old}
                         = i L r^{-2d} P(w).                        \tag{5}
$$
小的两个真实时间平移也成立连续取边界的论证。此时 $z_1,z_2$ 分别改为 $\epsilon+i(s-t_1),\epsilon+i(t+t_2)$，$2\epsilon-iL$ 改为 $2\epsilon-i(L+t_1-t_2)$。合并后分母为 $\big(r^2-(t_1-t_2+2i\epsilon)^2\big)^d$。在所用紧支上两点隔正的类空间距，两个 $z$ 的辐角差远离 $\pm\pi$，故 $\Psi$ 的指数衰减允许全部固定阶导数。这样 (5) 也给先按两时刻光滑涂抹、再限制到共同零时刻的边界。

## 切口微分

对参考磁波，旧坐标中 $iQ_0^{\rm old}$ 在右端为
$$
                  u^2\partial_u+y_1^2\partial_v
                                   +uy_1\partial_{y_1}+d u ,
$$
见 02 标量波 (4)。对 $c$ 求两次导数只留 $2\partial_u$，平移不改变双点核。因 $u_1-u_2=-L,\ v_1-v_2=L$，得
$$
       \frac{\partial_c^2 B_0(c;0,0)}{i\sqrt2}
                             =\partial_{x_1} r^{-2d}.
$$
从 $B_0$ 扣掉 $\sqrt2$ 倍的 (5)，并在 (1) 的 $P$ 上用 $\partial_c=L^{-1}\partial_w$，给真实配对
$$
      \frac{\partial_c^2 B(c;0,0)}{i\sqrt2}
            =\partial_{x_1} r^{-2d}-\frac{r^{-2d}}{L} P''(w).        \tag{6}
$$
此式先按磁权积分。与[真面稿 (1)](plane.md)比较，扣掉同一个二点导数，再用[真面线段换算](../shellflux/segment.md)。把线段参数 $\ell$ 换成 $w=\ell/r$，切口 $c=x_2+Lw$。左边因此给 $r/L$ 倍的线段密度，得到 (2)。对分布只须用两磁窗和 $h$ 的乘积测试；包住任一内段构形时可让两者沿 $x$ 分开且切口留空带，乘积窗在这类局部盒上稠密。

## 符号和判别

Gamma 因子及 $0\le D\le1$ 给 $P$ 的实解析性和 $P(0)=P(1)=0$ 的连续边值。对称性 $P(1-w)=P(w)$ 由偶性。若支撑中有未按 $d$ 伸缩的切线，前述单向支撑论证排除 $D=0$ 几乎处处。直接微分给
$$
   -P''(1/2)=\frac{4^{-(1-\delta)/2}}{2\Gamma(\delta)}
        \int 4(1-\delta+\xi^2)\Psi(\xi)\,\frac{d\xi}{2\pi}>0 .
$$
因此 (3) 成立。还可在开段内取一列非负紧支窗逼近中点。仅取全线段总量会混入端点，按 06 的公式其磁权平均在接触参数 $a=d$ 时已经自动为零。
