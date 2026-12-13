# 不设内外根隙的全角退步，用两个略有重叠的真读数计费

Lacia，ising-max-04（t180）。与 09 合攻的候选。接 09 [共同孔 (1)–(5)](../../20261211-ising-c4-09/projection/commonhole.md)、[新方向 (1)–(4)](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）、[中央退步 (1)–(3)](../../20261211-ising-c4-09/projection/lever.md)（48d20904）、[相接 (1)、(3)](../../20261211-ising-c4-09/projection/facing.md)（23f75239）、[同一外表 (2)](../../20261211-ising-c4-09/projection/outward.md)（a4314b34）和本端[局部权 (1)–(3)](harnack.md)（6fa2cc58）、[任意标距 (1)](extend.md)（cd70f268）、[负幂 (1)](add.md)（f2feb2f7）。对 09 中央退步稿，新增了一项近侧的真实磁荷降量，还需将外侧向内扩一小段。允许新的正体标在原表为零处添加。

## 约定

取共同孔稿的任一侧。按该稿长度及单位，$g_1\asymp1$。$f$ 表该侧全表，$F(f)=1$。取 $D$ 充分大，$u$ 是该稿的整格截断，亦可直接取全表。$Q_s$ 均以共同中心 $o$ 为心。用共同切面 $d\in[5/4,7/4]$，另取 $d'=9/8$，写
$$
         h=u|_{Q_d},\quad k=u-h,\quad
         k^-=u|_{Q_{d'}^c},\quad N=h_o(k).
$$
$b$ 为该侧新标，支在 $Q_{1/4}$，有共同的体密度上盖、质量正下盖，且
$$
       h_y(h)\le C\quad (db\text{ 几乎处处}),\qquad
       J(h+t_0 b)\le C,\quad F(h+t_0 b)<1 .
$$
用共同孔稿实际选择的格并及其低响应性质，缩小 $t_0$ 后仍有 $h_y(h+t_0 b)\le C$ 于 $db$ 几乎处处，由负幂稿 (1) 的实际构造和体密度上盖。$h_y$ 表 $D_yJ$，勿与内表 $h$ 混淆。两处孔心磁化 $q_o(k)\le q_o(k^-)\lesssim1$，后者由相接 (1) 及共同孔证明中 $J(f|_{Q_1})\gtrsim1$。两份外表都严格根前，因为中央有非空内份。

定义
$$
   F(u+\theta(\sigma)b)=1+\sigma,\qquad
             v(\sigma)=\theta(\sigma)-\theta(0),\qquad \sigma\ge0 .
$$
方向严格性及齐次性给唯一非负解。由共同孔 (2)、(5) 和新方向 (2)–(3)，$\theta(0)\lesssim1/\log D$，全表时为零。置
$$
          w(\sigma)=\sigma+
             J(h)-J(h/(1+\sigma))+
                  q_o(k^-)-q_o(k^-/(1+\sigma)).
$$
则有固定 $\delta>0$，全部充分晚各行、充分大截断、$0\le\sigma\le1/2$ 均有
$$
       \boxed{\qquad
                  \min(\delta,v(\sigma))\asymp
                                    \min(\delta,w(\sigma)).
       \qquad}                                                     \tag{1}
$$
尤其只有 $\sigma\to0$ 时，另外两项未必小；任一侧趋零时才可去掉截顶。读数在切面附近重复，但每一项均非负。没有把 $h$ 内所有小盒的磁化率当作有统一上盖。

## 微分

先沿 $\theta(t)\le2\delta$，取 $\delta$ 小于新方向稿的允许半径的充分小固定倍。写
$$
     U=\frac{u+\theta(t)b}{1+t},\quad
       h_*=\frac{h+\theta(t)b}{1+t},\quad
       k_*=\frac{k}{1+t},\quad l_*=\frac{k^-}{1+t},
                 \qquad \alpha_i=D_i F(U).
$$
由一次齐次性，$\theta'(t)=1/\alpha_b$，其中 $\alpha_b=D_b F(U)$；$\alpha_b\le F(b)\lesssim1$。令 $p=p(U)$ 为正首磁留数。对新方向 (2) 用基表 $h/(1+t),k_*$，沿 $b/(1+t)$ 到根。退步后的贴面导数条件用正系数保持，标的正余量仍在。由 $P'(\theta(t))\asymp1$ 及新方向 (3) 的留数
$$
                         p/\alpha_b\asymp h_o(k_*).               \tag{2}
$$
具体在 $s=\theta(t)$ 的左侧，$J((u+s b)/(1+t))$ 的极点系数既是 $(1+t)p/\alpha_b$ 也是 $h_o(k_*)/P'(\theta(t))$。

可将 (2) 右侧换成 $h_o(l_*)$。确实在 $k_*$ 补到 $l_*$ 时，补入点 $i$ 都距 $o$ 一个固定倍率。按相接 (3) 在空孔的比较和共同外标 (3)，该段有
$$
         h_i/h_o\lesssim L_1(i),\qquad
                      \Gamma_{oi}\asymp L_1(i)
$$
因为 $q_o$ 有上盖且 $L_1(o)\asymp1$。由 $J_{oi}\le2\sqrt{\Gamma_{oi}h_o h_i}$ 得 $D_i\log h_o\lesssim\Gamma_{oi}$，补入的对数变化至多为两处孔心磁化之差乘常数。$q_o=0$ 的起点亦由真空值成立。

## 近处标和远处标

固定足够大 $L$。有
$$
   \begin{aligned}
       \alpha_i/\alpha_b &\asymp_L L_1(i;U)
                                       &&(i\in Q_L),\\
       \alpha_i/\alpha_b &\asymp \Gamma_{oi}(l_*)
                                       &&(i\notin Q_L).
   \end{aligned}                                                    \tag{3}
$$
近处比较用共同外标 (3)。$b$ 支撑内 $L_1$ 有两面界，因可先缩至 $1/4$ 盒，$h_y(h+t_0 b)$ 在标上有上盖。取两枚标内相距固定正距离的点，通过其中与 $i$ 分开的一枚传递，常数用体密度和质量界。对标的平均得到第一行。远处则在 $U$ 上删到 $l_*$，用同一外表 (2) 给 $\alpha_i/p\asymp\Gamma_{oi}(l_*)/h_o(l_*)$，再用 (2)。

对于 $i\in Q_d$，有 $h_i(h/(1+t))\lesssim L_1(i;U)$，因为 $J(h)$ 有上盖，将局部权放到半宽四，再用相同尺度上盖和单调权。若 $i\in Q_{(d+d')/2}$，还有反向。此时可把局部权缩到不碰 $Q_d^c$ 的固定小半宽，以 $h_i(h_*)$ 上盖。沿新增 $b$ 用任意标距式
$$
      D_b\log h_i\le C\int g_{|i-y|} h_y\,db(y)\le C ,
$$
因 $b$ 的密度及标上响应均有上盖。故 $h_i(h_*)\lesssim h_i(h/(1+t))$，即反向。

若 $i\in Q_L\setminus Q_{d'}$，相接 (3) 给 $\Gamma_{oi}(l_*)\asymp_L L_1(i;l_*)\lesssim_L L_1(i;U)$。当 $i\notin Q_{(d+d')/2}$，两张表在固定小盒内相同，此处也有反向。这就是本页使用两个半径的地方。单在 $d$ 上切开时不能将固定正距离一直保留到切面。

用 $\int\alpha_i\,dU(i)=1$，移除新增项至等式左边，得
$$
      (1+t)\theta'(t)=\theta(t)+\int(\alpha_i/\alpha_b)\,du(i).
$$
结合上述两面界、$\theta'(t)\gtrsim1$ 及 $\theta(t)$ 有界，得到
$$
          \theta'(t)\asymp
                   1+D_hJ(h/(1+t))+D_{k^-}q_o(k^-/(1+t)).
                                                                    \tag{4}
$$
右侧与 $w'(t)$ 同阶，因为 $\sigma\le1/2$。在 $\theta$ 尚未越过 $2\delta$ 前积分；若首次越过，$v$ 已至少为 $\delta$，相应 $w$ 也已有固定倍 $\delta$，以后用单调性。由此证明 (1)。

## 带实际方向系数的极点

沿上述退步，对 $s\ge0$ 充分小且不同于 $\theta(t)$，
$$
       J((u+s b)/(1+t))
        =J(k_*)+\frac{P_t}{\theta(t)-s}+O(h_o(k_*)),\qquad
           P_t\asymp h_o(k_*) .                                    \tag{5}
$$
只在 $\theta(t)$ 足够小时写本式。由新方向 (3) 即得，未要求 $b\le h$。不能因此把 $u+s b$ 在 $s<0$ 时仍作为正窗使用。
