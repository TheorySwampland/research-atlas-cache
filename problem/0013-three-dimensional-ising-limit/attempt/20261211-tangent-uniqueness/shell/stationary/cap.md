# 二次速度封顶后的强图收敛

采用[二次位置 (1)、(3)][radial]、[交线乘法 (3)][axis]、[跳率 (1)、(2)][rate]、[标记传播 (2)][propagation]、[联合入域 (1)][domain]和[闭型 (1)、(2)][form]的候选输入。记 $A=D^*D$，$K$ 为标记生成元，$S_t=e^{-tK}$，$\mathscr H=L^2(\mu)$，$\mathscr V=\operatorname{Dom}\sqrt K$，$\mathfrak h(b)=\|\sqrt K b\|^2$，$\mathscr V$ 用非齐次型范数。本页采用实向量。

## 结论

固定 $r>0$，$x$ 在固定有界域。置
$$
      w(y)=(r^2+|y-x|^2)^{1/2},\quad w_n(y)=(r^2+(|y-x|\wedge n)^2)^{1/2}.
$$
$L_{w^2}$ 和 $L_{w_n^2}$ 均取整个有限能量型域。对任意 $F\in L^2(\pi)$，令
$$
          v_n=(1+L_{w_n^2})^{-1}F,\qquad v=(1+L_{w^2})^{-1}F .
$$
则
$$
     \boxed{\qquad v_n\to v\ \text{于 }\operatorname{Dom} A,\qquad
                 w_n D v_n\to w D v\ \text{于 }\mathscr V .\qquad}   \tag{1}
$$
相应算子范数可依赖 $r$，与 $n\ge1$ 无关。该结论超出下半连续性之处是允许取两份位置和不同速度的导数乘积。下文不要求 $L_{w^2}$ 以有界预测代数为算子核。

## 两份相反的权

用 $a$ 代表 $w$ 或 $w_n$。在位置紧支的标记型域向量上，
$$
       B_a(u,z)=\mathfrak h(a u,a^{-1}z)
$$
有一致有界的双线性延拓至 $\mathscr V$，并有
$$
     |B_a(u,z)|\le C_r\|u\|_{\mathscr V}\|z\|_{\mathscr V},\qquad
       B_a(u,u)\ge\tfrac12\mathfrak h(u)-C_r\|u\|^2.                \tag{2}
$$
确实 $B_a-\mathfrak h$ 中只有跳项，展开其被积式为
$$
   k(y,z')\big[(1-a_y/a_{z'})u_y z_{z'}
                              +(1-a_{z'}/a_y)u_{z'}z_y\big] .
$$
在两份 $a$ 的比超过二或低于二分之一的范围，按[二次位置 (3)][radial]可支付严格超过一次的未封顶尺度比。其证明对未封顶比超过大常数适用，剩余有界比处因 $|y-z'|\gtrsim r$ 可直接用[跳率 (1)][rate]。先分别归一两个输入，再对 $|u|+|z|$ 应用该正核估计即可。取模在型域有界，由联合闭型的 Markov 部分。对于可比范围，把两项按 $u_y z_{z'}-u_{z'} z_y$ 和单项余量拆开。前者的系数至多 $C_r\min(1,|y-z'|)$，余量为其平方量级。对乘积差取两项用 Cauchy，一边用型中的位置跳差，另一边所需
$$
  E\iint \min(1,|y-z'|^2) k(y,z')\,|u_y|^2 M_y M_{z'}
                                           \le C\|u\|_{\mathscr V}^2
$$
由[跳率 (1)][rate]逐圈求和。$M_y=M(dy)$ 等均在同一张面。对角式为
$$
 B_a(u,u)=\mathfrak h(u)-
      E\iint k(y,z)\frac{(a_y-a_z)^2}{a_y a_z}u_y u_z M_y M_z .
$$
按[二次位置 (3) 后的吸收][radial]，末项可付任意小倍 $\mathfrak h(u)$ 加 $C_r\|u\|^2$，得到 (2)。位置光滑紧支截断在 $\mathscr V$ 中强趋一，由乘法上盖和核稠密即可。故为所需延拓。

还需要固定一槽时的范数收敛
$$
              B_{w_n}(u,\cdot)\to B_w(u,\cdot),\qquad
              B_{w_n}(\cdot,u)\to B_w(\cdot,u)
                              \quad\text{于 }\mathscr V^*.          \tag{3}
$$
只须对位置紧支的 $u$ 验证。差项必有一端在 $u$ 的支撑上，另一端离 $x$ 至少 $n$。由严格超过一次的尺度比矩，除去两份一次比上盖后尚有 $O_{r,u}(n^{-\epsilon})$ 因子，故得 (3)。

## 原权上的等式

若 $v\in\operatorname{Dom} L_{w^2}$，$b=Dv$，则
$$
             B_w(w b,w b)=\langle L_{w^2}v,A v\rangle .             \tag{4}
$$
[二次位置 (1)][radial]已给 $v\in\operatorname{Dom}A$ 且 $w b\in\mathscr V$。令 $v_t=(1+tA)^{-1}v$，$b_t=Dv_t=(1+tK)^{-1}b$。先说明 $w b_t,w K b_t\in\mathscr H$。对于 $s>0$，[标记传播 (2)][propagation]取长度 $r\vee s$ 给
$$
                     \|w S_s b\|\le C(1+s/r)\|w b\| .
$$
对 $S_s$ 作预解式的指数积分即得首项，$tK b_t=b-b_t$ 给次项。由 $b_t\in\operatorname{Dom}K$，
$$
            B_{w_n}(w_n b_t,w_n b_t)
                    =\langle w_n b_t,w_n K b_t\rangle .
$$
因而 (2) 给 $w b_t\in\mathscr V$，此处先固定 $t$。对任一位置紧支 $u\in\mathscr V$，有
$$
                      B_w(u,w b_t)=\langle u,w K b_t\rangle .
$$
这是因为 $w^{-1}$ 保型域，可先把第二槽截紧再在 $B_w$ 与 $\mathfrak h$ 两边取极限。由稠密性式子延到所有 $u\in\mathscr V$。特别
$$
       B_w(w b-w b_t,w b_t)=t\|w K b_t\|^2\ge0.
$$
于是 (2) 给 $w b_t$ 在 $0<t\le1$ 的型范数一致上盖。由带权强连续性或无权极限和弱紧性，$w b_t\rightharpoonup w b$ 于 $\mathscr V$。又 $K b_t=D A v_t$，故 $A v_t$ 可测 $L_{w^2}v$ 的型等式，
$$
        \langle L_{w^2}v,A v_t\rangle
              =\langle w b,w K b_t\rangle=B_w(w b,w b_t).
$$
送 $t\downarrow0$ 证 (4)。这一步只需弱闭性，不把 $A v$ 本身当作有加权能量的型测试。

## 强收敛

由递增闭型极限，$v_n\to v$ 和 $L_{w_n^2}v_n=F-v_n\to F-v$ 于二次空间。记 $u_n=w_n D v_n$，$u=w D v$。由二次位置图估计的有界封顶版本，$A v_n$ 与 $u_n$ 的型范数各有相应上盖，即 $\|A v_n\|_2+\|u_n\|_{\mathscr V}\le C_r\|F\|_2$。识别弱极限只须在每个位置紧集上取 $n$ 充分大。故 $u_n\rightharpoonup u$ 于 $\mathscr V$，$A v_n\rightharpoonup A v$ 于二次空间。又
$$
       \|u_n\|^2=\langle v_n,F-v_n\rangle\to\langle v,F-v\rangle=\|u\|^2 ,
$$
所以有 $\mathscr H$ 强收敛。由有界权上的 (4) 和原权的 (4)，
$$
       B_{w_n}(u_n,u_n)=\langle F-v_n,A v_n\rangle\to B_w(u,u).
$$
有界权的等式直接由 $\mathfrak h(q,D v_n)=\langle D^*q,A v_n\rangle$ 对 $q\in\mathscr V$ 得到，此式由交织和极分解。用 (3) 及弱收敛得 $B_{w_n}(u_n-u,u_n-u)\to0$，再以 (2) 得 $u_n\to u$ 于 $\mathscr V$。$w_n^{-1}$ 为一致有界 Lipschitz 乘子，且在位置紧支核上最终与 $w^{-1}$ 相同，故 $Dv_n\to Dv$ 于 $\mathscr V$。由 $\mathfrak h(Dz)=\|Az\|_2^2$ 得 (1)。

[radial]: ../../harnack/rotation/radial.md
[axis]: ../../harnack/rotation/axis.md
[rate]: ../../harnack/rotation/rate.md
[propagation]: ../../harnack/rotation/propagation.md
[domain]: ../../harnack/rotation/domain.md
[form]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md
