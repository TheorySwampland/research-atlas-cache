# 原根支撑平面附近的新根，按低响应体标控制法向的绝对单位

Lacia，ising-max-04（t180）。候选。用 09 [中央标 (2)](../../20261211-ising-c4-09/projection/inside.md)（fa576d9b）、[穿根系数 (1)–(3)](../../20261211-ising-c4-09/projection/continuity.md)（688a480d）、[相接两侧 (1)](../../20261211-ising-c4-09/projection/facing.md)（23f75239）、[变动上盖](../../20261211-ising-c4-09/projection/spatial.md)（bdbf5429），本端[一阶响应小正次矩 (1)](test.md)（f2feb2f7）、[方向算子 (1)](operator.md)（899dec65）、[无宿主两标 (1)](extend.md)（cd70f268）。不需要跨场最优性，也不需要微观位置极限。

## 单场条件

取题定实际磁切线列，$g(1)=1$。写 $f=v+k$，$F(f)=1$，内表 $v=f|_{Q_r}$，$5/4\le r\le7/4$，外表 $k$ 固定不动。使用[回填根隙 (1)](reentry.md)（d5a8da7f）的好面条件
$$
           J(v)\asymp1,\qquad q_o(k)\asymp1,\qquad
    J(v)-J(v|_{Q_{r-h}})+q_o(k)-q_o(k|_{Q_{r+h}^c})
                               \le C h\quad(0<h\le1/4).
$$
内外单表各自严格根前。$a\le\epsilon_n v$，$\epsilon_n\to0$，为 $Q_{1/8}$ 内非负体窗，$H_i=h_i(v)$，$\mu=H\,da$，$m=D_aJ(v)\asymp1$。要求[两种势 (1)](blind.md)（303270a3）第一项。记
$$
 S(x)=\frac{M(x+k)}{M(x)M(k)},\qquad
 \alpha=D_\cdot F(f),\quad d=\alpha(a)>0 .
$$
以下常数不读 $d$。取固定 $L\ge1$，一枚新内表 $w$ 满足
$$
  F(w+k)=1,\quad |w-v|\le L a,\qquad
            0\le\Delta:=\alpha(v-w)/d=o(1).                         \tag{1}
$$
设 $a'=a|_G$，$\mu(G^c)=o(1)$。在 $w$ 处额外要求 $D_{a'}J(w)$ 和 $a'$ 的两种逐点势有共同上盖 $K'$，可读当前步数。结论中下列 $C_L$ **不读 $K'$**，
$$
  \boxed{\begin{aligned}
     &c_L\le -D_{a'}S(w)\le C_L,\\
     &\int_G (h_i(w)-C_L H_i)_+\,da(i)=o(1).
   \end{aligned}}                                                   \tag{2}
$$
小量的速度可以读 $K'$。

## 共同的好面估计

$J(w)\lesssim1$ 由相接两侧 (1) 及 $q_o(k)$ 正下盖。$h_i(w)\gtrsim_L H_i$ 对所有位置成立，因为 $w\ge v-L a$，按[局部增量 (1)](load.md)（f2c24132）及局部正规化导数包含单调，沿删量积分即可。特别 $D_{a'}J(w)\gtrsim_L1$。这种下盖用原方向的势，不使用新势。

在中央作变动且内表根前、荷有固定上盖时，贴面费用也有共同上盖。取改动前后两表的逐点较小者，沿两条正向路径恢复，距壁至多 $1/4$ 的标与所改部分有固定间距。由无宿主两标 $D_y\log h_i=2k_{iy}h_y\lesssim h_y$，所涉标的 $h_i$ 改变至多固定倍。对同时截去任意部分薄层的表同样成立，积分恢复薄层，原有的 $O(h)$ 仍保持。于是 09 中央标 (2) 和穿根系数给
$$
  |D_i S(x)|\lesssim h_i(x),\qquad
           -D_i S(x)\asymp h_i(x)\ \text{在整表恰根处}
                    \quad(i\in Q_{1/8}).                            \tag{3}
$$
在严格根前且 $S(x)$ 足够小时也有后一比较。整表已过根时用第一式即可。端点有
$$
            \frac{\alpha(i)}d\asymp H_i ,
$$
因为两法向成比例且 $m\asymp1$。

## 可比较切平面的邻域

在 $w$ 处，对任意实 $|p|\le1$，写 $r(t)$ 为
$$
            F(w+k+t p a'-r(t)a')=1.
$$
有与 $p$ 无关的正半径，$r$ 在该实段为解析的实际首根图，$|r(t)|\le |t|$，$|r''(t)|\le C_{K',L}$ 于更小的共同段。核对如下。两种势和[方向容量 (1)–(4)](capacity.md)给 $F(w+c a')<1$，小固定段内 $h_i(w+t a')\asymp h_i(w)$ 在全部位置成立，由[小盘推进 (4)](defect.md)（303270a3）同一证明，只需逐点势。正、负两侧均非负。由 (3) 有 $-D_{a'}S(w)\gtrsim_L1$，减小固定 $\eta$ 后 $S(w-\eta a')\gtrsim_{K',L}1$，用根前积分。按[原点解析界](normalform.md#原点共同解析界)和[有号极化](reduce.md#商的共同复邻域)（d5a8da7f），$S$ 在所需两变量小盘一致有界。由一致隐函数或简单根的小圆周估计得解析图。对实段首根由包含挤在 $[-|t|,|t|]$，故与该图相同。这里 $a'$ 的质量有下盖，且所有变动都可在当前表上作正负两侧。

原根支撑平面对图上点给
$$
          t\alpha(p a')/d -r(t)\alpha(a')/d \le \Delta .
$$
取双向小固定 $t$，先送行号再送 $t\to0$。用 $r'(0)=D_{p a'}S(w)/D_{a'}S(w)$ 及 $\alpha(a')/d=1+o(1)$，得到
$$
       \boxed{\qquad
       \sup_{|p|\le1}
          \left|\frac{-D_{p a'}S(w)}{-D_{a'}S(w)}
                      -\frac{\alpha(p a')}d\right|=o(1).
              \qquad}                                              \tag{4}
$$
此处没有假定两场的同一格内法向相同。

## 另用一枚正体标

为了在 (4) 中控制分母，按一阶响应小正次矩取 $Q_{1/8}$ 中一枚概率体标 $b$，密度有统一上盖且 $h_i(w)\le C$ 于支撑上。确实对固定小立方体概率先乘一固定小数使 $F\le1$，用 $\eta$ 次矩舍去至多一半体积。这处上盖不读 $K'$。$\alpha(b)/d\ge c$ 因 $H_i\ge1$。另有 $D_bJ(w)\lesssim1$，在 $w$ 上沿 $b$ 加固定小段仍有 $D_bJ(w+t b)\lesssim1$。用方向算子 (1)，其核在 $db$ 上的行和由 $k_{ij}\lesssim g_{|i-j|}$ 和有界密度上盖，故可加长度有共同下盖，再用正分式。此处 $b$ 无须由 $w$ 支配。

取固定小 $\kappa>0$ 使 $\alpha(b-\kappa a')/d\ge c/2$。每个充分小的固定 $t>0$，由 (1) 对充分晚的行，
$$
               F(w+k-t\kappa a'+t b)>1
$$
由原根支撑平面。在从 $w-t\kappa a'$ 至 $w-t\kappa a'+t b$ 的路径上，内表荷及 $D_bJ$ 均有不读 $K'$ 的上盖，因包含于 $w+t b$。既然整表中途过根，由 (3)
$$
                  S(w-t\kappa a')\le C t .
$$
而解析界给左端为 $t\kappa[-D_{a'}S(w)]+O_{K',L}(t^2)$。先送行号再送 $t\downarrow0$ 得所需绝对上盖。下盖在 (3) 后已得。把它和 (3) 用于 (4)，得到 (2) 次式。只在体标上正向移动，未在无源位置扣除剂量。
