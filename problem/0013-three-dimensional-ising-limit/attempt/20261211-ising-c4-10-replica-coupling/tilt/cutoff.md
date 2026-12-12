# 以远端一阶响应分开强源和弱源

ising-c4-10 内部 tilt。采用[实正源包络 (3)–(4)](envelope.md)、t13s [删去三次项 (3)–(5)](../../20261211-tangent-uniqueness/field/wedge/endpoint.md)、[六点与五次能量 (1)](../../20261211-tangent-uniqueness/field/wedge/six.md)、[临界角速度 (2)–(3)](../../20261211-tangent-uniqueness/field/sector/speed.md)、[环带损失 (1)](../../20261211-tangent-uniqueness/field/cube/shell.md)和 09 端[首根上盖 (2)](../../20261211-ising-c4-09/radius.md)的候选输入。本组用 $a$ 表弱源、$b$ 表强源，$g(r)^2=K(r)$ 表二点。

设 $f\ge0$ 为有界紧支面源，$s_f(x)=Dq(f)[x]$。写
$$
  \begin{aligned}
      a&= f\,\mathbf1_{\{s_f\ge1/2\}}, & b&=f-a,\\
      H(f)&=q(f)-Dq(f)[f], & T(f)&=q(f)+\tfrac12 H(f),\\
      H_5(f)&=T(f)-DT(f)[f], & D_5(f)&=\int f-T(f),\\
      V_a(x)&=\iint K(\operatorname{diam}(x,y,u))a(y)a(u)\,dy\,du,
                  & E_5(a)&=\int a V_a^2.
  \end{aligned}
$$
$S_f$ 仍为[三标稿](triple.md)的环带和，不是 $s_f$。则
$$
 \boxed{\begin{aligned}
      q(b)+ E_5(a)+\int a(1-s_f)^2
                &\le C H_5(f),\\
     V_a(x)\le C_1 S_f(x)&\le C_2(1-s_f(x))
                                \qquad\text{对 }a\text{ 几乎处处}.
 \end{aligned}}                                                     \tag{1}
$$
若另将 $f=f_++f_-$ 分成任意两份非负源，并用同一限制取 $a_\pm$，则
$$
 \boxed{\quad
       \iiint K(\operatorname{diam}(x,y,u))\,
                      a_+(x)a_-(y)a(u)\,dx\,dy\,du
           \le C\big[H_5(f)-D^2 q(f)[f_+,f_-]\big].
       \quad}                                                       \tag{2}
$$
特别地，左边二色出现的槽可以任意交换。

## 强源付给五次振幅

按同向稿，$T$ 的一阶偏导在零与一之间，混合二阶偏导非正，允许同一方向。因此 $H_5$ 在正源上逐项非减。写
$$
       q(t f)=\int\frac{t}{1+t^2 x}\,d\rho_f(x) .
$$
则
$$
       H=2\int\frac{x}{(1+x)^2}\,d\rho_f,\qquad
       H_5=4\int\frac{x^2}{(1+x)^3}\,d\rho_f,\qquad
                             H^2\le q H_5 .                        \tag{3}
$$
最后用 Cauchy。若一份源 $k$ 的首根倒数有固定上盖，则 $E_5(k)\le C H_5(k)$，因为 $x$ 支撑有相应上盖，且 $\int x^2 d\rho_k$ 可比于 $E_5(k)$。

对于任一 $k$，记 $\sigma_i(v)=Dq(\sqrt v k)[i]$。它是概率的 Laplace 变换，用[射线稿 (2)](ray.md#对实窗的变分)，面上可先以源权积分或取几乎处处的密度。故
$$
        (1-s_k(i))^2\le 2[1-\sigma_i(1)+\sigma_i'(1)]
                             =2(1-DT(k)[i]).
$$
确实 $(1-e^{-x})^2\le2(1-(1+x)e^{-x})$，再用 Jensen。若 $k$ 首根倒数有固定上盖，则
$$
          \int k(1-s_k)^2\le2(D_5(k)+H_5(k))\le C H_5(k).           \tag{4}
$$

需注意 $s_f<1/2$ 不保证 $s_b<1/2$。故在 $b$ 上再分一次，
$$
                   c=b\mathbf1_{\{s_b<1/2\}},\qquad d=b-c .
$$
[实源稿 (4)](envelope.md#剪出响应较强的部分)用于 $b$ 给 $q(c)\le C H(b)$，由 (3) 有 $q(c)\le C\sqrt{q(b)H_5(f)}$。另一方面，$k=a+d$ 的首根倒数有统一上盖。确实，对每个 $v\le a$ 有 $q(v)\ge Dq(f)[v]\ge |v|/2$，每个 $v\le d$ 也有 $q(v)\ge Dq(b)[v]\ge |v|/2$。三次直径能量满足 $\mathcal E(v)\le C |v|$，由实源稿 (4) 的二幂盒证明，任意更小子源在每盒仍满足同一下盖。两种子源相加的能量至多为两者之和的常数倍，故 09 端首根上盖适用。这里 $|v|=\int v$。

接着对任意 $k,c\ge0$ 有
$$
                 \int k(s_k-s_{k+c})\le2 q(c).                     \tag{5}
$$
事实上 t13s [第三个标记 (2)](../../20261211-tangent-uniqueness/field/sector/speed.md#实图上的第三个标记)写
$$
           -D^2_{ij}q(F)=\sum_l F_l W_{ijl}(F)
$$
其中 $W$ 实非负且逐项非增。对 $0\le t\le1$，$tk+v c$ 介于 $t(k+v c)$ 和 $k+v c$ 之间，因此
$$
       -D^2 q(tk+v c)[k,c]\ge t\,[-D^2 q(k+v c)[k,c]] .
$$
积 $v,t\in[0,1]$ 后左边等于 $q(c)+q(k)-q(k+c)\le q(c)$，即得 (5)。

现在 $f=k+c$，由 (4)、(5) 和 $0\le s_k-s_f\le1$ 可知
$$
   \tfrac14 |d|\le\int k (1-s_f)^2
        \le 2\int k(1-s_k)^2+2\int k(s_k-s_f)
        \le C[H_5(f)+q(c)] .
$$
用 $q(b)\le q(c)+|d|$ 及 $q(c)\le C\sqrt{q(b)H_5(f)}$ 吸收，得到 $q(b)\le C H_5(f)$。把这个界代回去，再用 $E_5(a)\le C H_5(a)$，便有 (1) 第一行。

## 弱源位置上的势

对任意面盘 $U$，$|a\mathbf1_U|\le2q(f\mathbf1_U)$。三点直径按距第一点的最大距离分层，直接得到 $V_a\le C_1 S_f$。t13s [环带下盖 (1)](../../20261211-tangent-uniqueness/field/cube/shell.md#下界)的证明还给出
$$
                       s_f(x)\le\exp[-c S_f(x)] .
$$
确实其原格证明中先得到的就是对所有半径的累积内盒磁荷平方和。同一原格上中心站若有正源，可先撤去，导数只增大。为传递，先限在有限个物理二幂半径，格半径取相近的二幂，允许扩大固定倍并用滑动幂。漏掉一枚站的物理源质量趋零，所有有限个累积磁荷按面窗传递。若中心随格宽移动，只须其趋于指定位置，格胞截断所差的 $L^1$ 质量趋零。导数用正测试弱传递，不需要格点导数逐点收敛。以此传递指数上盖，再增大有限半径组，即得几乎处处的所述式子。在 $s_f\ge1/2$ 处用 $-\log s_f\le2(1-s_f)$ 得 (1) 第二行。

## 双色三标

仍写 $W$ 为实图分解，以下可先在有限图上计算。若有一远端归一，所有 $W$ 都包括相同正系数。取前两槽对称版本。写 $W(F)[v_1,v_2,v_3]$ 为三个方向的求和。则
$$
 \begin{aligned}
 W(f)[b,f,f]=W(f)[f,b,f]&=-D^2 q(f)[b,f]\le 2 T(b),\\
 W(f)[f,f,b]&\le 2 T(b)+C H_5(f).
 \end{aligned}                                                       \tag{6}
$$
第一式用 $-D^2 q(f)[b,f]=2(DT(f)[b]-Dq(f)[b])$，由 $b\le f$ 和 $T$ 的混合二阶符号得 $DT(f)[b]\le T(b)$。第二式用 t13s [速度稿 (3)](../../20261211-tangent-uniqueness/field/sector/speed.md#实图上的第三个标记)的交换估计。具体将第三槽同第二槽交换，误差以 $f_i f_j f_k$ 加权后的绝对和至多 $C S''(1)$，其中 $S(v)=Dq(\sqrt v f)[f]$。由其[实谱计算](../../20261211-tangent-uniqueness/field/sector/speed.md#回到实谱)，$0\le S''(1)\le C H_5(f)$。

另有
$$
                 W(f)[f,f,f]=-D^2 q(f)[f,f]=3H(f)-2H_5(f).          \tag{7}
$$
$H$ 逐项非减，故 $W(a)[a,a,a]\le W(f)[f,f,f]+2H_5(f)$。上一节的一阶响应完全单调还给出
$$
      [W(0)-W(a)][a,a,a]\le C\int x^2\,d\rho_a(x)\le C E_5(a).
$$
确实 $W(\sqrt v a)[a,a,a]=-2\partial_v Dq(\sqrt v a)[a]$；其从 $0$ 到 $1$ 的降幅至多 $2\partial_v^2|_0 Dq(\sqrt v a)[a]$。由 (1)、(6)–(7) 得
$$
           0\le[W(0)-W(f)][a,a,a]\le C H_5(f).                     \tag{8}
$$
这里 $T(b)\le 3 q(b)/2$。所以上式也可将三枚 $a$ 分别减小为 $a_+,a_-,a$。再以
$W(f)[a_+,a_-,a]\le W(f)[f_+,f_-,f]=-D^2q(f)[f_+,f_-]$
上盖其余项。零场 $W(0)$ 为 $-D^3 q(0)$，按 t13s [带远腿四点核](../../20261211-tangent-uniqueness/rigidity/vertex.md)逐点可比于三点直径核，即为 (2)。

## 使用面窗

有限图中的 (5)–(8) 可以先消去所有辅助权，只保留固定阶的源微分不等式。例如 (8) 与双色读数合并保留零场三阶密度和普通实 Hessian，随后才传递。前面的所有分区只在切线上形成，固定分区后按各个实际子源的格胞积分回代。面上 $2b_*<2$，故[六点稿的最后一节](../../20261211-tangent-uniqueness/field/wedge/six.md#连续传递)所用的两个二点核在这里也由互不重复的变量积分，固定面窗的射线与磁荷源导数按[射线稿](ray.md)传递。09 端首根上盖只需把给定切线的面窗 $a,d$ 用格胞质量逼近。每一格子子权可按格内原质量的比例连续分配，三点格胞核由连续直径核的常数倍上盖，故正锥能量比的一致上盖足够。固定复紧集收敛及 Hurwitz 传递首根下界。
