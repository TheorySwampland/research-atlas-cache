# 重叠窗口的二端差分

Lacia，ising-09。在[精确三次幂交接](../audit/handoff.md#逼近精度的路线)的建议上完成可求和估计。使用[同根损失 (1)–(4)](../cosine/pairloss.md)、[三组压差 (5)](../../20261211-ising-kac-fold/series.md)与[单窗幂余项 (2)](projection.md)，保留上游候选前提。

## 外表的滑动和

观察站为 $0$，不施场。以 $a\ge1$ 为起点，取 $j\ge0$ 的环 $2^ja\le|x|_\infty<2^{j+1}a$，场记为 $w_j$，只考虑有限支撑非负场 $w=\sum_j w_j$。负环号补空。记
$$
     t_j=g(2^ja)Q(w_j),\quad S=\sum_j t_j^2,\quad
     \epsilon=\sup_j t_j,\quad L(u)=1-b_0(u).
$$
空环令 $t_j=0$。同根稿的固定宽度估计对以上各起点一致，所用环都只涉及固定相对几何，有限小半径由同稿的小尺度证明覆盖。对 $J=[l,l+m-1]$ 记 $w_J=\sum_{j\in J}w_j$，定义
$$
      D_m^F=\frac1m\sum_{l\in\mathbb Z}F(w_{[l,l+m-1]}),\qquad
      R(u)=\tfrac12\sum_{x,y}\rho(0,x,y)\mu_u(x)\mu_u(y).
$$
取整数 $K\ge4$，有
$$
 \begin{split}
   \big|L(w)-(2D_{2K}^{L}-D_K^{L})\big|
                  &\le C(S^2+2^{-\gamma K}S),                      \tag{1}\\
   \big|L(w)-(2D_{2K}^{R}-D_K^{R})\big|
                  &\le C\big(S+2^{-\gamma K}+2^{NK}\epsilon^c\big)S . \tag{2}
 \end{split}
$$
$C,\gamma,c>0$，$N<\infty$，均为模型常数。每个窗口中的磁荷按该窗重新计算。第二式取 $K$ 为 $\log_2(1/\epsilon)$ 的充分小正倍数即可得到 $C(S^2+\epsilon^{c'}S)$，无环数或半径依赖。

## 双差远尾

写 $u=w_i,v=w_{(i,j)},z=w_j$，$j-i\ge4$。对任意函数 $F$ 写
$$
      \Delta_{ij}F=F(u+v+z)-F(u+v)-F(v+z)+F(v).
$$
下证
$$
               \sum_{j-i>K}|\Delta_{ij} L|
                   \le C(S^2+2^{-\gamma K} S).                     \tag{3}
$$
在[同根稿](../cosine/pairloss.md)的共同删根记录上令 $A=P_G-P_D$，$Y=e^{-2A}$，$X=1-Y$，$I_G$ 与 $I_D$ 为零背景的交叉压差。先对有限宿主和有限剂量逐根估计。令 $p=A(u+v)-A(v)$、$q=A(v+z)-A(v)$。由 GKS 二者非负。FKG、GHS 使得原图与删图在背景 $v$ 的混合差都在零和各自的无背景值之间，故
$$
    |\Delta_{ij} A|\le I_G(u,z)+I_D(u,z),\qquad
    |\Delta_{ij}Y|\le
       2|\Delta_{ij} A|+Y(v)(1-e^{-2p})(1-e^{-2q}).                \tag{4}
$$
后式是将 $A(u+v+z)$ 换成非负数 $A(v)+p+q$，再用指数在非负半轴上的 Lipschitz 界。

令 $u'=w_i+w_{i+1}$，$z'=w_{j-1}+w_j$，有
$$
 \begin{split}
       p&\le A(u')+I_G(w_i,w_{[i+2,j-1]}),\\
       q&\le A(z')+I_G(w_j,w_{[i+1,j-2]}).
 \end{split}
$$
例如第一式把 $w_{i+1}$ 取作共同背景，展开出 $A(u')-A(w_{i+1})$ 与余下的混合差，再同样用 FKG、GHS。定义
$$
         d_i=Ct_i\sum_{|l-i|\ge2}2^{-\alpha|l-i|}t_l ,
         \qquad \sum_i d_i\le CS .
$$
由[同根交叉压差 (2)](../cosine/pairloss.md)，上列两份压差分别至多 $d_i,d_j$。故 (4) 中的乘积至多 $(X(u')+2d_i)(X(z')+2d_j)$。把以上 $X,Y$ 的有界不等式按同根稿先耗尽再送远。令 $s_i=t_i+t_{i+1}$，$s'_j=t_{j-1}+t_j$。用 $E_*X(u')\le C s_i^2$、$E_*X(z')\le C(s'_j)^2$ 和[同根二阶 (4)](../cosine/pairloss.md)，得
$$
   |\Delta_{ij} L|
    \le C(s_i^2+d_i)((s'_j)^2+d_j)
                   +C2^{-\gamma(j-i)}s_i s'_j .
$$
首项求和至多 $CS^2$，尾项逐差距用 Cauchy，再对 $j-i>K$ 求和至多 $C2^{-\gamma K}S$，即 (3)。可在此后取硬钉极限。

## 消掉短距权重偏差

任一满足 $F(0)=0$ 的函数在有限整数区间的值都等于区间内各单环值及各 $\Delta_{ij}F$ 的和，对两个端点分别望远镜相消即可。于是 $D_m^F$ 中单环系数为一，双差系数为 $(1-(j-i)/m)_+$。在 $2D_{2K}^F-D_K^F$ 中双差系数在 $j-i\le K$ 时恰为一，其余介于零与一之间。(3) 给 (1)。

每一非空窗口宽 $m\le2K$，最内半径 $R_0=2^{\max(l,0)}a$，外半径至多 $2^mR_0$。由次可加与滑动幂，
$$
       \theta_J=g(R_0)Q(w_J)\le C2^{Nm}\epsilon,\qquad
       \theta_J^2\le C2^{Nm}\sum_{j\in J}t_j^2.
$$
故[单窗 (2)](projection.md)使 $|L(w_J)-R(w_J)|\le C2^{Nm}\epsilon^c\sum_{j\in J}t_j^2$，这里已增大 $N$。每层被恰好 $m$ 枚窗覆盖，除以 $m$ 后可求和，得 (2)。

若把所有 $\mu_{w_J}$ 换成同一测度 $\nu$ 在相应窗口的限制，且 $\nu$ 在各环总质量至多 $Q(w_j)$，则相应的二次式滑动组合与 $\frac12\sum_{x,y}\rho(0,x,y)\nu(x)\nu(y)$ 之差至多
$$
              C\sum_{j-i>K}2^{-\alpha(j-i)}t_it_j
                   \le C2^{-\alpha K}S .                           \tag{5}
$$
此处 $\nu$ 限于非负且支撑在所取各环内。每对站的权重仍为双差系数，用 $\rho(0,x,y)\le Cg(2^ja)^2$ 对 $i<j$ 和滑动幂即可。更换分配本身的代价见[外部损失](exterior.md)。
