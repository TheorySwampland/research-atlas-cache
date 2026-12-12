# 删除固定内核后，每个远半径都留下整尺度的磁荷差

Lacia，ising-max-09。候选。接[固定盒 (1)](balance.md)、[同窗响应 (1)–(5)](calibrate.md)（c0ce07f8）、[内点 (1)–(5)](anchor.md)（7add726b）及[长度 (1)–(3)](span.md)（702a92c0），04 [同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）、[局部比 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、01 [删根 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。

## 量与均匀性

沿用固定盒稿的场列和同一份 $v=v_i$，下文读 $W=W_i$，$g_r$ 仍可取 $Z_i$ 的二点根。固定半径取极限的约定如下。所有结果对任一固定有限段 $r_0\le r\le R_{\max}$ 在足够晚的行上成立，常数不读 $R_{\max}$。所需行号可读该段。由 $\delta_{R_{\max}}$ 的固定下盖、$\tau_i+\epsilon_i\to0$，同窗响应稿在任意预定的扩大段上均可用。长度稿给每个固定长倍率段的真质量下盖，亦给
$$
          \sum_{r_0\le 2^j r_0\le R}\delta_{2^j r_0}^{-1}
                                \le C/\delta_R,\qquad
                         \delta_R\lesssim R^{-\nu} .               \tag{1}
$$
$R$ 取在所述范围内，下端预先固定足够大。后一步只用每 $T$ 倍的固定比例下降及 $0<\delta_r\le1$。

取足够大的固定 $l$，删去 $a=f_l=v|_{Q_l}$，$f_r=v|_{Q_r}$，$k_r=f_r-a$ 于 $r\ge l$。可要求 $\nu_0(\partial Q_l)=0$，其中 $\nu_0$ 是固定盒稿的原质量极限。存在固定 $r_0\ge 4l$，对所有 $r\ge r_0$ 按以上约定有
$$
         \boxed{\qquad
           J_W(f_r)-J_W(k_r)\ge c/g_r .
         \qquad}                                                   \tag{2}
$$
不假定 $W$ 的任何谱隙。

## 选择一个内点

取 $l$ 足够大使 $l,2l,4l$ 都在同窗响应稿适用范围，且 $Q_{\eta l/2}$ 已有固定正质量，$\eta$ 为[内外 (5)](basin.md)的小比例。可按长度稿从 $Q_{\eta l/2}$ 中再取一段固定倍率环。存在 $x\in Q_1$ 使
$$
                      q_x(f_l)+h_x(f_l)\le C_l .                   \tag{3}
$$
为证此式，以 $E=f_l$，$u_s=E|_{Q_s(x)}$，$j_s=J(u_s)$。同窗响应给 $J(E)\le C/g_l$。按 04 测试矩 (1)，$h_x(E)$ 在 $Q_1$ 的体积下有统一正次矩。沿半径增长，取 $y$ 位于新面，04 同盒两点 (1) 给
$$
             \Gamma_{xy}(u_s)\le C g_s^2 h_x(E)h_y(u_s).
$$
因此
$$
         q_x(E)\le C h_x(E)
                   \sum_{s=4l\,2^{-j},\ j\ge0}g_s^2 j_s .
$$
这里 $dj_s$ 是按 $h_y(u_s)\,dE(y)$ 分配的径向增量。可按固定行的有界密度在正半径上积分后将半径送零，点腿近点用局部可积核。每个 $s$ 的 $j_s$ 在 $Q_1$ 上的体积积分至多 $C s^3 J(E)$，因为 $J(u_s)$ 由 $E$ 的均分磁荷在该盒的质量上盖，或对正级数逐项积分。用 $2\beta<3$ 使上式和号内的量有公共一阶矩上盖。选两量同时有界的点即得 (3)。

## 同一内点的两种读数

同窗响应 (2) 先在 $l$ 再在任一 $r\ge l$ 用，注意 $\delta_l$ 有固定下盖，得
$$
        \alpha_W(x)\asymp1,\qquad h_x(f_r)\asymp
                             1/(g_r\delta_r).
$$
现在沿 $r$ 从 $l$ 增大，新面距 $x$ 与 $r$ 可比，故同盒两点式仍可用。每个 $[s,2s]$ 段对 $q_x$ 增量的贡献至多
$$
              C g_s^2 h_x(f_{2s}) J(f_{2s})\le C/\delta_{2s}.
$$
由 (1)、(3) 及相邻倍率的亏量比较，有 $q_x(f_r)\lesssim 1/\delta_r$。反之，删核后 $k_r$ 与 $x$ 有固定空区，前述 $Q_{\eta l/2}$ 中正质量和内外 (5) 给 $q_x(k_r)\le C_l$，中心平移的常数可预先缩小 $\eta$。故
$$
              h_x(k_r)\le 1+q_x(k_r)J(k_r)\le C_l/g_r .
$$
这里使用 01 删根 (3) 前的 $\Gamma_{xy}\le G_{xy}+q_x q_y$ 送另一端到无穷远。最后的 $1$ 由固定 $l$ 及滑动幂吸收。

按 01 删根 (4) 沿 $k_r+t a$ 积分并用 Cauchy，得到
$$
       \big(\sqrt{h_x(f_r)}-\sqrt{h_x(k_r)}\big)^2
            \le [q_x(f_r)-q_x(k_r)] [J(f_r)-J(k_r)] .
$$
按 (1) 取固定 $r_0$ 使第一项平方至少为 $c/(g_r\delta_r)$，得到 (2)。

## 小配分比时的内点式

补记内点稿 (2) 的根前版本。沿用该稿 (1) 及单位，允许 $F(h+k)\le1$，置 $S=M(h+k)/(M(h)M(k))$。$x$ 在内半盒，导数只动内表且包含分母。有常数 $c_0,c,C>0$ 使
$$
      \boxed{\qquad
         0\le-D_x^h S\le C g_R h_x(h),\qquad
         S\le c_0\quad\Longrightarrow\quad -D_x^hS\ge c g_R h_x(h).
      \qquad}                                                      \tag{4}
$$
上盖在无外侧质量下盖时也成立。确实非负性用内点稿 (5)，上盖用该稿 (3)–(4) 取 $\lambda=1$。若沿列同时有 $S\to0$、$-D_x^h S/(g_R h_x(h))\to0$，同一仿射族在 $t=1$ 仍一致趋零。原壁标一次分子非负，Wronskian 再迫使全段有正下盖。用原稿固定 $t_0$ 及过根后负段单调原样矛盾。原稿的 (3)–(4) 本身只要求两张分表分别严格根前。对任意下表用上盖时，内外深度常数由正系数及相同贴壁区域的包含性保留。
