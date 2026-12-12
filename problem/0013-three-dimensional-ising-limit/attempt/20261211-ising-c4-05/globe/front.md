# 窄锥内由外向内加源的梯度单调性

Lacia，ising-05。用[分片上盖 (3)–(6)](ceiling.md)、t13v [有序边界相对投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)、[有限屏中转 (1)](../../20261211-ising-kac-fold/modular/relay.md)、t13t [单镜比较 (2)](../../20261211-conformal-locality/choice/magnetic/opening.md#原格一张镜的正源比较)、10 端[正源小包 (6)](../../20261211-ising-c4-10-replica-coupling/tilt/cavity.md#平面正源的一个局部增量)的候选输入。下文的中转版允许用正场代替硬屏，另行核对。所有结论均保留上游的核验状态。

## 结论

在任一实际切线的水平面上记
$$
  \mathcal C_a=\{q:q_1>0,\ |q_2|<a q_1\},\qquad
    m_H(x)=E_H X(x),\quad \Gamma_H(x,q)=\operatorname{Cov}_H(X(x),X(q)).
$$
$\nabla_1$ 表磁化观测点 $x$ 的位置偏导，写 $D(H)=\nabla_1m_H(0)$。存在固定小常数 $a,\tau,c>0$。若 $q\in\mathcal C_a$，$r=q_1$，有界紧支非负面源 $H$ 支在 $\overline{\mathcal C_a}\cap\{p_1\ge r\}$，则
$$
        \boxed{\quad
         m_H(0)\le\tau g_X(r)\quad\Longrightarrow\quad
          \nabla_1\Gamma_H(0,q)\ge c\,\Gamma_H(0,q)/r .
                 \quad}                                            \tag{1}
$$
$\Gamma_H(0,q)$ 指分离点插入，允许 $q$ 在给定源的支撑上。场单位固定任意。关键是相对界，允许 $q$ 处已受到很强的局部屏蔽。

因而令 $f_s=f{\bf1}_{\{q_1\ge s\}}$，$0<s\le t$，$f\ge0$ 支在此锥内。若 $m_f(0)\le\tau g_X(t)$，则
$$
        D(f_s)-D(f_t)
               \ge c [m_{f_s}(0)-m_{f_t}(0)]/t\ge0 .               \tag{2}
$$
按第一坐标从大到小把源加入即可。精确地，$-\frac d{ds}m_{f_s}(0)$ 是沿切口对 $f(q)\Gamma_{f_s}(0,q)$ 的线积分，$D$ 同式取观测点偏导。在紧正半径区间先用指数级数截断，逐次将最小第一坐标积分，再用磁点固定小壳与普通 Wick 上盖传到全指数，得绝对连续性和几乎处处微分式。$g_X(s)$ 随 $s$ 非增。

## 两份相对估计

先在原格说一个局部估计。$J$ 是任一固定实背景，$x$ 周围有半径 $d$ 的完整无场盒。$z$ 在盒外，$B$ 只读 $x$ 周围半径 $c_0d$ 的小盒。则
$$
       |\operatorname{Cov}_J(\sigma_z,B)|
              \le C\,\Gamma_J(z,x) E_0|B|/g_d .                    \tag{3}
$$
确实先给 $\sigma_z$ 分别取两种符号，按 FKG 将无场盒外壁保序耦合，逐对应用[相对投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)，用磁荷上界，最后乘 $\operatorname{Var}_J(\sigma_z)/2$。同理，若用两份有序外场的均值差替代协方差，右边改成相应 $x$ 点均值差。取经过小壳投影的磁点，由同稿的局部 Harnack 论证，$\Gamma_J(z,x')\asymp\Gamma_J(z,x)$ 在 $|x'-x|\le c_0 d$ 成立。可沿固定个数的无场球相连。

在实际切线上，若两份正源在 $x$ 周围半径 $d$ 的球中都为零且一大一小，写 $w(x)$ 为大源与小源的磁化之差。则
$$
       |\nabla^k w(x')|\le C_k d^{-k} w(x)
                                  \qquad(|x'-x|\le c_0' d).        \tag{4}
$$
对 $\Gamma_J(z,x)$ 亦同。先按 (3) 的均值差版本在有界体柱函数上传递，再延到内小球的可积读数，给出密度上盖 $C w(x)/g_X(d)$。用[磁点及任意固定导数的小壳代表](../../20261211-conformal-locality/local/point.md)，其费用 $C_k g_X(d)d^{-k}$，得 (4)。截断二点的版本可先给外点加非负小窗再求右导数，或直接用 (3)，外点处的普通源允许非零，由 Wick 去带。下面仅用正源。

另一份估计涉及小盒内部。若 $J\ge0$ 全部支在格点 $q$ 周围半径 $s\ge1$ 的小盒，则
$$
      \Gamma_J(q,p)
            =\ell_J(q)G(p-q)[1+O((s/|p-q|)^\gamma)]
                               \qquad(|p-q|\ge C_*s) .             \tag{5}
$$
这是[有限屏中转 (1)](../../20261211-ising-kac-fold/modular/relay.md)的正场版本。在小盒内另添自由鬼点，接上 $J$，将它钉正。核对该稿各步如下。

* 外中转壳的小盒仍是完整无场区。(3) 给出所用 Harnack 比。两份样本在鬼点同为正，分歧实簇的同簇率仍是协方差的一半。外中转壳上的命中上盖及翻簇的一次范数估计只在完整小盒内使用双域厚度，故[原稿 (3)–(4)](../../20261211-ising-kac-fold/modular/relay.md#一张中转壳)不变。给定中转壳后外图仍是原格，逐图样的远端磁投影误差同样成立。
* [原稿 (6)](../../20261211-ising-kac-fold/modular/relay.md#删去接到内图样的一致簇)的参照只需一枚钉正的鬼点，域及两色实键的正关联保留。其一致实簇走出 $B_{Ls}(q)$ 的概率在将小盒接线后由两端接线臂上盖 $C g_{Ls}/g_s$。也可先把鬼点与其全部邻站的同域键加至接线，再把邻站所在小盒一并接线。与源点的分歧实路作交时，仍用相同的两项递增事件。揭出一致实簇并翻转第二层，在余图的跨删域边处出现相应非负层间键，新增的鬼点边只在内盒中。故[原稿 (7)–(8)](../../20261211-ising-kac-fold/modular/relay.md#删去接到内图样的一致簇)用的两个外中转盒仍完整，删去整个 $B_{Ls}(q)$ 后的单层下盖完全相同。
* 于是外壳上的有号投影误差可除以实际的远端系数 $\ell_J(q)$，得到 (5)。原图取自由耗尽。此核对只用固定外接方式保持内外间的完整环带，允许 $q$ 本身连到鬼点。

在连续场用 (5) 比较两个远端时，只取比值而不必先定义 $\ell_J$ 的极限。譬如 $C$ 支在 $B_{\delta r}(q)$，$r=q_1$，$|\tilde x|\le c_1r$，有
$$
       \frac{\Gamma_C(\tilde x,q)}{\Gamma_C(0,q)}
           =\frac{K(|\tilde x-q|)}{K(|q|)}+O(\delta^\gamma).
$$
若分母为零则以乘回的形式理解。用 (4) 取二阶及二点的相同界，以步长 $r\delta^{\gamma/2}$ 插值。由 $\eta_X$ 的共同正下盖，先选定 $\delta$ 足够小，就有
$$
                  \nabla_1\Gamma_C(0,q)
                        \ge c_2\,\Gamma_C(0,q)/r ,                 \tag{6}
$$
这里仅需 $a\le1/8$。

## 用过当前点的斜镜移开其余源

以下 $C=H{\bf1}_{B_{\delta r}(q)}$、$E=H-C$。再选 $a\ll\delta$。反射平面为过 $q$、法向 $(e_1-e_3)/\sqrt2$ 的斜面，将 $E$ 的位置 $p$ 改成
$$
                 p'=(r,p_2,p_1-r).
$$
$C,E$ 都在同一闭侧，$q$ 不动。窄锥保证对 $p\in\operatorname{supp} E$，
$$
       |p-q|\ge\delta r,\qquad
       p_1-r\ge c_3 |p-q|,\qquad |p|\asymp_\delta |p-q|.
$$
事实上 $|p_2-q_2|\le a(p_1-r+2r)$。令反射源为 $E'$。由[单镜比较 (2)](../../20261211-conformal-locality/choice/magnetic/opening.md#原格一张镜的正源比较)，
$$
              0\le m_{C+E}(q)-m_C(q)
                              \le m_{C+E'}(q)-m_C(q).               \tag{7}
$$
镜上点可先用镜内小窗，欧氏不变性允许此方向，源和点的碰撞按可积二点去掉。

对右边有
$$
           m_{C+E'}(q)-m_C(q)
              \le C_\delta\,\Gamma_C(q,0)\,
                                      m_E(0)/K(r).                 \tag{8}
$$
给出证明。按 $|p'-q|\asymp s$ 的二幂档，分成半径为 $\epsilon s$ 的小包 $V$，$\epsilon$ 固定充分小。每包离 $C$ 及 $q$ 都有 $c s$ 缓冲，因其高度至少 $c_3s$。GHS 允许逐包上盖。先在原格处理实际尺度 $\tilde s\asymp Rs$ 的一包。记 $a_V$ 为包的原格磁荷，$W_V$ 为归一似然，$z$ 为包中心。则
$$
 \begin{aligned}
       m_{C+V}(q)-m_C(q)
             &=\frac{\operatorname{Cov}_C(\sigma_q,W_V)}{E_CW_V}
                     \le C a_V\Gamma_C(q,z).
 \end{aligned}
$$
此行所有量用原自旋。分母至少一。分子先对 $W_V-1$ 在与 $C,q$ 分离的小壳上作无场投影，上确界至多 $Ca_V g_{\tilde s}$，由[正源奇偶投影 (1)](../../20261211-tangent-uniqueness/defect/merge.md)。再用 (3)，得上式。

若 $s$ 足够大于 $r$，(5) 给
$$
               \Gamma_C(q,z)
                      \le C_\delta\Gamma_C(q,0)
                               G(\lfloor Rs\rfloor e_1)/g_{\lfloor Rr\rfloor}^2 .
$$
若 $\delta r/2\le s\lesssim r$，可在远离 $C$ 和 $q$ 的一条固定比例管中，把 $z$ 经正高度连到原点。沿管用 (3) 后的 Harnack，有限步的常数允许依赖 $\delta$，得到同一上界。将原格各包沿格面面对角镜反射回去，磁荷不变。其中心离原点的距离与 $Rs$ 在 $\delta$ 相关的常数倍内。按[分片加法 (3)–(4)](ceiling.md#各小片的磁化可加到常数倍)，
$$
          \sum_V a_V G(\lfloor Rs\rfloor e_1)\le C_\delta m_E(0)
$$
以原格单位成立。取格极限得 (8)。在此步可沿格点近似 $q$ 取过该站的面对角镜。镜面开侧的格胞质量随源一并反射到竖直面，有限格距误差在固定窗的 Wick 展开中消失。

## 换成截断二点的相对误差

在非负场 $k$ 下，[双流删除 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)及三次变分对称给
$$
       0\le -\partial_p\Gamma_k(x,q)
                  =-\partial_x\Gamma_k(p,q)
                           \le 2 m_k(x)\Gamma_k(p,q),
$$
$\partial$ 此处指源的变分。沿 $C+tE$ 积分并用 (7)–(8)，对 $|x|\le c_1r$ 得
$$
 \begin{aligned}
    0\le\Gamma_C(x,q)-\Gamma_H(x,q)
        &\le 2m_H(x)[m_H(q)-m_C(q)]\\
        &\le C_\delta\,\Gamma_C(0,q)
                                      \frac{m_H(0)^2}{g_X(r)^2}.
 \end{aligned}                                                       \tag{9}
$$
最后用 (4) 的局部比较及 $m_E(0)\le m_H(0)$。所有点变分也可先在有限格写成普通站的式子再传递。两份截断二点的二阶位置导数都至多 $C\Gamma_C(0,q)/r^2$，由 (4) 和 GHS。故在 (9) 用长度 $\tau r$ 的差商，由 $m_H(0)/g_X(r)\le\tau$ 得两份一阶导数之差至多 $C_\delta\tau\,\Gamma_C(0,q)/r$。选 $\tau$ 充分小，按 (6) 得 (1)。

**范围。** 本页只给把新源放在先前全部源最靠里的一面时的梯度符号。$m_H(0)/g_X(r)$ 的小量条件与窄锥方向都保留。
