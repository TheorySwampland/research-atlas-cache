# 实际切线的三次变分式和梯度

采用[原格相对精度 (1)](relative.md)、[切线磁荷传递 (3)–(4)][charge]、[三标传递](../cosine/stretch.md)、[磁荷凹性](../coefficient/charge.md)、[变分式 (1)–(4)](../deform/value.md)。全部上游沿用候选条件。这里取题定最近邻格的一条实际磁切线 $X$ 或其任意正倍数，$K=K_X$。非负有界紧支源 $h$ 按三维体元积分。令
$$
      \mathfrak e(h)=\sup_{x,\ r>0}
             \sqrt{K(r)} Q_X(h\mathbf1_{B_r(x)}),
      \qquad P_X(w)=\tfrac16\iiint \rho_X w^{\otimes3}.
$$
球取最大范数。记
$$
  V_X(h)=\max_{0\le w\le h}\left\{\frac32 |w|-\frac12\int\frac{w^3}{h^2}
                                       -P_X(w)\right\},\qquad
  w_h=\operatorname*{arg\,max}_{0\le w\le h},\qquad
  b_h=DQ_X(h).
$$
$w_h$ 指上式唯一极大点，$|w_h|=V_X(h)$，$b_h$ 指一阶密度。零分母处被积式取零。随着 $\mathfrak e(h)\to0$，一致有
$$
 \boxed{\quad
    |Q_X(h)-V_X(h)|+
      \int h\left|b_h-(w_h/h)^3\right|=o(Q_X(h)).
 \quad}                                                            \tag{1}
$$
单位任选，形状、支撑、密度和首根均无共同上盖要求。误差可对所有 $0\ne v\le B h$ 按各自的 $Q_X(v)$ 同时计算，$B<\infty$ 固定。因 GHS 有 $\mathfrak e(v)\le\max(1,B)\mathfrak e(h)$。与[先前的总质量误差](../deform/value.md)相比，(1) 除以 $Q_X(h)$ 后仍趋零。特别地任意两份固定正倍率的 $X$ 均可在同一份源列上用 (1)，由[容量比较 (1)–(3)][capacity]及滑动幂，其 $\mathfrak e$ 相互可比。

## 从格点传递

先固定一枚 $h$。取实现该切线的尺度 $R\to\infty$，格胞 $C_i=R^{-1}(i+[0,1)^3)$，场单位 $u_R\asymp1/g(R)$，令
$$
          h_i^R=u_R\int_{C_i} h,\qquad p_i^R=\tanh h_i^R,
               \qquad x_i=i/R .
$$
有 $\sup_i h_i^R\to0$，故正质量胞上 $p_i^R/h_i^R\to1$ 一致。格上 $Q(h^R)/u_R\to Q_X(h)$，见[传递 (3)][charge]。固定有界可测 $h$ 也成立，由光滑非负 $L^1$ 逼近和两侧磁荷对正源的 $L^1$ Lipschitz 上盖。切线上的对应定义与指数读数一致，由固定共同密度、紧支下的二点近对角可积及 Wick。这里无须对变动的 $h$ 统一取格极限。

格上 $L=1$ 的 $e$ 满足
$$
                     \limsup_R e(h^R)\le \mathfrak e(h).          \tag{2}
$$
确实半径 $s\ge1$ 的格球以质量上盖磁荷，乘 $g(s)$ 后，$s/R$ 小时至多 $C_{h,X}(s/R)^{3-\beta}$，$s/R$ 大时至多 $C_{h,X}(s/R)^{-\alpha}$，由滑动幂。其余球可以沿近极大列取半径比和中心的收敛子列，非空者的中心除以 $R$ 后留在有界域内。场截到球内与截到固定极限球的质量差除以 $u_R$ 后趋零，因球面零测且密度固定。又 $u_R g(s)\to\sqrt{K(r)}$，$r=\lim s/R>0$，证毕。

以 $V^R$ 表[格上公式 (1)](relative.md)的值。断言
$$
                        V^R/u_R\longrightarrow V_X(h).           \tag{3}
$$
在格上取极大点 $v^R$，由[该稿 (2)](relative.md)有 $0\le v_i^R\le p_i^R$。令 $h(C)=\int_C h$，在各胞取 $z_R=v_i^R/(u_R h(C_i))\in[0,1]$，空胞取零。抽取关于 $h\,dx$ 的弱星极限 $z$。则
$$
 \frac{|v^R|}{u_R}\to\int z h,\qquad
 \liminf_R\frac1{u_R}\sum_i\frac{(v_i^R)^3}{(p_i^R)^2}\ge\int z^3h,
 \qquad
 \frac1{u_R}P_*(v^R)\longrightarrow P_X(zh).
$$
第二项是凸积分的下半连续性。最后一项用 $u_R^2\rho(i,j,l)$ 作核，以三份 $v^R/u_R$ 积分。互异点组的紧集上核一致收敛，且格胞拉回后非全重项由 $C_{X,h}(1+|x-y|^{-2\beta})$ 控制，$x,y$ 为前两标，$\beta<3/4$。这是滑动幂和按三点直径的全几何上盖，相距不到两胞时也可直接用格上常数乘 $u_R^2$。全重项按零。因各权拉回后均受 $h$ 支配，碰撞区域一致可去，余下用有限个乘积测试逼近。故 (3) 的上界成立。

反向给定 $0\le z\le1$，取 $v_i^R=p_i^R$ 乘 $z$ 在 $C_i$ 中的 $h$ 加权平均。各胞均值在 $L^3(h\,dx)$ 收敛至 $z$，由连续函数逼近及 Jensen 收缩即可，故第二项也有等式极限。取 $z=w_h/h$ 得下界。综合 (2)–(3) 与格上 (1)，分别在每个固定 $h$ 上取得任意小相对误差再对角，即证 (1) 的值部分。

## 一阶密度

设 $|a|\le1$ 可测，$0<\eta<1/2$，令 $v=h(1+\eta a)$。按 $Q_X$ 凹性及值部分，
$$
  \eta\int h a b_h
       \ge Q_X(v)-Q_X(h)
       \ge V_X(v)-V_X(h)-o(Q_X(h)).
$$
在 $V_X(v)$ 试用 $w_h$。即使 $w_h$ 某处大于 $v$ 也可行，因为截回 $v$ 只会增加线性项与局部三次项之和，并降低 $P_X$。展开 $(1+\eta a)^{-2}$，得右端至少
$$
           \eta\int h a(w_h/h)^3
              -C\eta^2\int w_h^3/h^2-o(Q_X(h)).
$$
余项第一笔使用 $\int w_h^3/h^2\le |w_h|=V_X(h)$，因此只按磁荷计。令 $a$ 为 $(w_h/h)^3-b_h$ 的符号，先让 $\mathfrak e(h)$ 趋零，再令 $\eta\downarrow0$，证得 (1)。

## 尚缺的强度

令 $M=|h|,\ Q=Q_X(h)>0$。由 (1) 只直接推出
$$
      DQ_X(h)[h]\ge (1-o(1))Q^3/M^2-o(Q).
$$
当 $Q/M\to0$，末项仍可大于正主项。这给出了真实变分值的相对精度，尚未给出[精确幂目标 (H)](../audit/handoff.md)。以下问题也没有据此解决。给出 $Q(h)$ 在 $h\mapsto v\le B h$ 上的相对误差，能否把支撑内每处梯度的三次根先积分再按 $Q$ 归一？

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[capacity]: ../../20261211-scale-rigidity/capacity/continuum.md
