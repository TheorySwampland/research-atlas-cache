# 在各个小尺度都有质量时，中心磁化增量的归一极限

ising-max-04（t180），Lacia。候选。接[改动外表 (1)–(5)](outer.md)、[正测度探针 (1)–(2)](probe.md)（2047145a）、[跨圈乘法 (1)](route.md)（18426027）。在同一条题定实际磁切线任意正单位上写 $g$ 为二点根，$Q_r=Q_r(o)$，$m_{s,r}=m|_{Q_r\setminus Q_s}$，$m_{<r}=m|_{Q_r}$。内半径为零时 $Q_0$ 取空集。测度均为正 Radon 测度，$F$ 按 01 [固定测度 (1)](../../20261211-c4-01-dilation-order/walk/charge.md)（be4ad611）及全部有界盒限制的上确界读取。

## 两个极限

给 $F(m)\le1-d$，其中 $0<d<1$。对任意 $r>0$，外表 $u$ 支在 $Q_r^c$，$F(m_{<r}+u)\le1-d$。则存在
$$
 \boxed{\begin{aligned}
     H_m(r)&=\lim_{s\downarrow0}
                  \frac{h_o(m_{s,r})}{h_o(m_{s,1})},\\
     L_{m,r}(u)&=\lim_{s\downarrow0}
                \frac{q_o(m_{s,r}+u)-q_o(m_{s,r})}{h_o(m_{s,1})}.
 \end{aligned}}                                                     \tag{1}
$$
$H_m(r)$ 严格正；$L_{m,r}(u)$ 在 $u\ne0$ 时严格正。两式均为相对收敛，零量照零读。对 $s/\min(1,r)\to0$ 及上述所有数据一致，包括 $u$ 的外径和 $d$ 固定时的整份 $m$。$h_o$ 的分母本身允许趋于无穷。没有假设 $q_o(m)$ 存在。

还有
$$
 \begin{aligned}
   \frac{H_m(R)}{H_m(r)}
            &\asymp_d h_o(m_{r,R}),\\
   g(R)H_m(R)&\le C_d(r/R)^\rho\,g(r)H_m(r)
                                             &&(R\ge r),          \tag{2}\\
   0\le L_{m,r}(u)-L_{m,r}(u|_{Q_R})
            &\le C_d(r/R)^\rho g(r)H_m(r)  &&(R\ge r).
 \end{aligned}
$$
特别 $L_{m,r}(u)\le C_d g(r)H_m(r)$。若 $0\le w\le u$，固定 $B>1$，则有
$$
      L_{m,r}(u)-L_{m,r}(w)
         \ge c_{d,B}\,g(r)^2 H_m(r)\,(u-w)(Q_{Br}).               \tag{3}
$$
若 $u=m|_{Q_r^c}$，$g(r)m(Q_{Br}\setminus Q_r)\ge c>0$，则读数与 $g(r)H_m(r)$ 同阶。

## 在两个尺度之间插入一标

先对体窗。若 $v,v'$ 相差在 $Q_s$ 内，$\tilde v,\tilde v'$ 在 $Q_s$ 内有同一对底表，且 $v,\tilde v$ 及 $v',\tilde v'$ 分别相同至 $Q_l$，$s<l$，四份均有固定余量，则
$$
        \frac{h_o(v')}{h_o(v)}
               =(1+o_d(1))\frac{h_o(\tilde v')}{h_o(\tilde v)}
                                           \quad(s/l\to0).         \tag{4}
$$
这里 $\tilde v,\tilde v'$ 也要求只在 $Q_s$ 内不同。将半径 $\sqrt{sl}$ 的点 $i$ 作中间标，在左边用改动外表 (3) 换成 $\Gamma_{oi}(v')/\Gamma_{oi}(v)$，再用该稿 (1) 换到底部相同的两张表上，最后换回 $h$。这只需有限次相对比较。

取 $0<s'<s<l=\min(1,r)$，$v=m_{s,r}$，$v'=m_{s',r}$，另两份将 $r$ 换成一。由 (4) 直接得 (1) 首式的相对 Cauchy 性。对于 $q$ 增量，在 $v+t u,v'+t u$ 用改动外表 (3) 读 $\Gamma_{oz}$ 的比，$z$ 在 $u$ 支撑内。再由 (4) 将这个比换成 $h_o(m_{s',1})/h_o(m_{s,1})$，乘法相对误差在 $0\le t\le1$ 和所有 $z$ 一致，沿剂量积分即得第二式。对于固定有限份有界支撑测度，先把各标签同核磨光，内外距离边界任取固定倍缓冲，(4) 的证明和积分比较不变，传递只用正测度探针 (1)。无界外表再取外截断即可。给定固定 $s>0$，上述 $q$ 增量和 $h$ 均有限，非零外表使增量严格正，由二点下盖。故相对 Cauchy 性确给有限正极限。

## 定价

按[分段 (3)](product.md)（1821504f）和跨圈乘法 (1) 得 (2) 前两行。沿外表增量对半径 $D\ge r$ 的圈用跨圈乘法 (1)，中心半径取 $r/2$，在已加外表或将要加的表上用 $h_o$ 的 $Q_r$ 限制。故每圈积分上盖为
$$
             C (r/D)^\rho g(r) h_o(m_{s,r}).
$$
这里用局部 $g(D)b_z(D)$ 对该圈的外表积分有统一上盖，理由同[正测度探针 (2)](probe.md)。逐圈求和，得 (2) 末行。对 $[r,Br]$ 上任意非负增量，由[分段 (1)](product.md)，$\Gamma_{oz}$ 下盖为 $c_{d,B} g(r)^2 h_o(m_{s,r})$。积分得 (3)。传递前可换同一半径的固定小倍数避免磨光后的交叠，这只影响常数。
