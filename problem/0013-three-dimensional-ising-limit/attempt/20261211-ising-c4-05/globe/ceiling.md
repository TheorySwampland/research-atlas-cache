# 任意正源的单站比有共同上盖

Lacia，ising-05。采用 t13s [完整环带 (3)](../../20261211-tangent-uniqueness/higher/corridor.md)、[正源奇偶投影 (1)](../../20261211-tangent-uniqueness/defect/merge.md)、[三次容量 (1)](../../20261211-tangent-uniqueness/defect/capacity.md)、[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)，t13t [磁点导数](../../20261211-conformal-locality/local/point.md)、[镜根删除](../../20261211-conformal-locality/choice/magnetic/delete.md)和 t13v [正源位移 (2)–(3)](../../20261211-ising-kac-fold/generator/profile.md)的候选输入。以下推导不需 07 排慢漂移、非定常平均或任一尚缺的比较方向。

## 结论

在任一单位距二点归一的实际切线 $X$ 上，用[三强度稿](turn.md)记号，$K(r)=g_X(r)^2$，$m_f(0)=E_f X(0)$，
$$
       v_f(0)=\int |q|^2 f(q)K_f(0,q)\,d^2q,\qquad
                     J(f)=v_f(0)/m_f(0).
$$
对任何非零非负光滑紧支面窗 $f$，支撑离 $0$ 有正距，令 $f_s(q)=s^{-2}f(q/s)$。有共同常数 $C$，
$$
 \boxed{\begin{aligned}
      0<J(f)&\le C,\\
       C^{-1} s^{-2\beta}
           &\le m_{f_s}(0)/m_f(0)\le C s^{\beta-2\alpha}
                                               &&(s\ge1),\\
       \int_0^T J(f_{e^t})\,dt&\ge (2\alpha-\beta)T-\log C
                                               &&(T\ge0).
 \end{aligned}}                                                     \tag{1}
$$
其中 $1/2<\alpha\le\beta<3/4$ 为滑动幂。常数不依赖切线、支撑、窗形、场强或涉及的半径档数。另有小盘内的定量校准，对任意 $q_0\ne0$、$r=|q_0|$、$0<d<d_0$，
$$
         \operatorname{supp} f\subset B_{dr}(q_0)
       \quad\Longrightarrow\quad
                |J(f)-\eta_X(r)|\le C d^\gamma ,
                \qquad \eta_X(r)=-rK'(r)/K(r).                     \tag{2}
$$
$\gamma>0$ 固定。这里 $v$ 按两倍的 t13v 修正定义。式 (1) 第三行没有给每一处的严格正下盖。

## 各小片的磁化可加到常数倍

先在原格作估计，$g_l=G(l e_1)^{1/2}$。将非负有限源 $h$ 分成 $h_i$，每片支在半径不超过 $\delta r_i$ 的小盒，中心 $q_i$ 距原点为 $r_i\ge1$。各档 $2^j\le r_i<2^{j+1}$ 至多 $C_\delta$ 片。$\delta>0$ 固定充分小。可将面上每档细分得到这些片，允许非负的光滑单位分割。记 $m=m_h(0)$，$m_i=m_{h_i}(0)$，$a_i$ 为 $h_i$ 的远端磁荷。下文的格上 $m$ 指未改自旋单位的磁化。只需所有 $r_i$ 大于固定常数。

接一枚自由鬼点 $b_i$ 代表 $h_i$。按[完整环带 (3)](../../20261211-tangent-uniqueness/higher/corridor.md)以及[正源奇部 (1)](../../20261211-tangent-uniqueness/defect/merge.md)，有
$$
       m_i\asymp a_i g_{r_i}^2,\qquad
       m_i\le C g_{r_i},\qquad
       \|\Pi_i U_i\|_\infty\le C a_i g_{r_i}.
                                                                    \tag{3}
$$
$U_i=\sinh(\sum h_i\sigma)/E e^{\sum h_i\sigma}$，$\Pi_i$ 给定中心 $q_i$ 周围半径 $c r_i$ 的小壳，$c$ 为充分小固定数，$\delta\ll c$。第一项用远端 $0$ 与小盒之间完整的环带。第二项是外场磁点上盖，也可直接在原点周围固定比例 $r_i$ 的壳上条件化。上述上盖对任意源强成立。

有
$$
                 \boxed{\qquad m\le\sum_i m_i\le C m .\qquad}       \tag{4}
$$
左边由 GHS。为证右边，把各片涂成有限种颜色，使同色每隔至少四档才再出现，且每档每色至多一片。固定颜色，从外向内添加。用 $V$ 表在加入 $i$ 前已有的更远同色源，用 $T_i$ 表加了自由鬼点 $b_i$ 的零场图。则
$$
               0\le m_{T_i,V}(b_i)
                =\frac{E[U_i e^{\sum V\sigma}]}
                       {E[(\cosh(\sum h_i\sigma)/E e^{\sum h_i\sigma})
                                             e^{\sum V\sigma}]}
                            \le C a_i g_{r_i}\le C m_i/g_{r_i}.
$$
分子用 (3) 的小壳，分母由 GKS 至少是 $E e^{\sum V\sigma}$。另有
$$
          m_V(0)\le m_{T_i,V}(0)\le m_{h_i+V}(0)\le m .
$$
首步在 $V$ 配自己的正鬼点后用增键 GKS，次步在 $T_i$ 将 $b_i$ 钉正。以 $\Gamma_{T_i,V}$ 为此背景的截断相关，则
$$
 \begin{aligned}
         m_{h_i+V}(0)-m_V(0)
             &\ge \frac{\Gamma_{T_i,V}(0,b_i)}{1+m_{T_i,V}(b_i)},\\
         \Gamma_{T_i,V}(0,b_i)&\ge m_i-m\,m_{T_i,V}(b_i).
 \end{aligned}
$$
第二行由非负源下的原二点不低于零源二点。因此若 $g_{r_i}\ge C_0 m$，$C_0$ 足够大，每次增量至少 $m_i/4$。同色此类增量总和不超过 $m$。其余各档 $g_{r_i}<C_0 m$，从最先出现的一档起向大半径按 (3) 的 $m_i\le C g_{r_i}$ 和滑动幂求几何和，总和也至多 $C m$。颜色数固定，证 (4)。

## 小片的磁化导数及校准

在实际切线取 $f_i$ 支撑在 $B_{\delta r}(q_i)$，$r=|q_i|$。按普通格胞权 $h_{i,z}=f_i(z/R)/(R^2 g_R)$ 实现。上述 $a_i g_{\lfloor Rr\rfloor}$ 由 (3) 至多是 $C m_{h_i}(0)/g_{\lfloor Rr\rfloor}$。因此在极限上，若有界 $B$ 只读离 $q_i$ 超过 $c r$ 的外部场，便有
$$
      |E[B\sinh(\xi(f_i))]/M(f_i)|
                         \le C\frac{m_{f_i}(0)}{g_X(r)}E|B| .
                                                                    \tag{5}
$$
先在有界连续外柱函数上用 (3) 并取极限，指数尾用固定窗 Wick，随后按外部律的有界密度延拓。$c$ 可选得使原点和附近固定比例小壳均在所用外部。

按[磁点导数壳代表](../../20261211-conformal-locality/local/point.md)，对 $|x|\le c' r$，磁点及其 $\ell$ 阶位置导数在半径为 $r$ 小比例的壳上有 $C_\ell r^{-\ell}g_X(r)$ 上盖。它们取整体翻号奇部，和倾斜似然只须保留 $\sinh$ 部分。故 (5) 给
$$
                 |\nabla^\ell m_{f_i}(x)|
                           \le C_\ell r^{-\ell}m_{f_i}(0).
                                                                    \tag{6}
$$
由[位置式 (2)](../../20261211-ising-kac-fold/generator/profile.md)及 $K_{f_i}\ge0$，
$$
            v_{f_i}(0)\le C q_i\cdot\nabla m_{f_i}(0)
                                       \le C m_{f_i}(0).
$$
这里 $|q|^2\le C q_i\cdot q$ 于支撑上。分片取和，$K_f\le K_{f_i}$ 由镜根删图，故 $v_f(0)\le\sum_i v_{f_i}(0)\le C m_f(0)$。末步用 (4) 对固定有限分片传极限。严格正性按[法向二点下盖](../../20261211-conformal-locality/choice/magnetic/pressure.md)。

若支撑半径更小，至多 $dr$，则用 (3) 的完整环带相对误差，对 $|x|\le c'r$ 一致有
$$
          \frac{m_{f_i}(x)}{m_{f_i}(0)}
              =\frac{K(|x-q_i|)}{K(r)}+O(d^\zeta).
$$
这里在取极限前让同一枚小源的磁荷在两个端点抵消，$\zeta>0$ 是环带指数。按 (6) 取二阶及二点的同一上盖，以步长 $rd^{\zeta/2}$ 插值得
$$
                  q_i\cdot\nabla m_{f_i}(0)/m_{f_i}(0)
                                      =\eta_X(r)+O(d^{\zeta/2}).
$$
位置式中 $|q|^2=(q_i\cdot q)(1+O(d))$，得 (2)。

## 保质量伸缩下的三次容量

先在原格将每枚站 $z$ 送到坐标逐项向下取整的 $\lfloor sz\rfloor$，$s\ge1$，保留其场强。映射单射，一切非零点距和原点距都在统一常数倍内乘以 $s$。同一片的原中心取相应像点，缩放后的分片仍满足 (3)–(4) 的条件，预先缩小 $\delta$ 即可。记新源 $h^{(s)}$。

按[三次容量](../../20261211-tangent-uniqueness/defect/capacity.md)，每片的 $a_i$ 与
$$
       \sup\left\{\sum w_z:\quad 0\le w_z\le\tanh h_{i,z},\quad
        E(w)=\sum_{z,p,q}w_zw_pw_q\,G(\max(1,\operatorname{diam}\{z,p,q\})e_1)
                                      \le\sum w_z\right\}
$$
可比，直径用最大范数。对一张权表及其放大后对应表，滑动幂给能量核在 $[C^{-1}s^{-2\beta},C]$ 倍原值之间，含三标完全重合的对角情形。故
$$
                      c a_i\le a_i^{(s)}\le C s^\beta a_i .
$$
具体地将原表乘一个小正常数即可在新侧满足约束。新侧可行表拉回再乘 $c s^{-\beta}$ 即在旧侧可行。结合 (3) 与 $c s^{-2\beta}\le g_{s r_i}^2/g_{r_i}^2\le C s^{-2\alpha}$，再按 (4) 求和，得到 (1) 第二行的原格式。

对每个固定实 $s\ge1$ 取切线极限。推前场表虽在新格上留空位，磁读数仍以 $f_s$ 为极限。事实上原求和中每个 $z/R$ 改成 $\lfloor sz\rfloor/R$，格上非零点距有原来的统一比例下盖。每份 Wick 配对仍有面内可积上盖，同格点贡献按 $R^{-2}/g_R^2\to0$，故固定阶展开和指数尾如[一格稿](alternate.md#在一格高度读出每一份证人)的普通磁腿部分。常数对 $s$ 一致，得第二行。

## 对数半径的平均

令 $k=f_{e^t}$，对磁化分子和配分同时作逐边运动微分，得
$$
 \begin{aligned}
    -\frac d{dt}m_{f_{e^t}}(0)
      =v_k(0)-\frac12\iint |z-w|^2 k(z)k(w)
           \big[m_k(0)K_k(z,w)-N^k_{z w}(X(0))\big]\,d^2z\,d^2w .
 \end{aligned}
$$
$N^k_{z w}(X(0))$ 表倾斜下在 $z,w$ 插两枚法向导数及原点的一枚普通磁腿。中括号非负，因为每个镜根删图都只减小原点磁化。逐项微分时位置平方乘法向二点只付普通可积二点。由此
$$
             -\frac d{dt}\log m_{f_{e^t}}(0)\le J(f_{e^t}).
$$
积分并使用 (1) 第二行即可。

**仍缺。** 本页只给所有实正窗的一致上盖、相对磁化估计和伸缩平均下盖。它们没有把 $J$ 夹在所需的同一个磁维数上，也没有排除[三强度](turn.md)的严格峰谷。
