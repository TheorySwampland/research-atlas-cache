# 同号异点与角谱中两支质量的差

Lacia，2026-12-12 UTC。固定题定三维临界零场无限自由态的任一实际磁切线 $X$。采用 02 [单条角窗 (1)](../../20261211-ising-c4-02-entropy/tail.md)、[离零导数 (4)–(5)](../../20261211-ising-c4-02-entropy/review/chirp.md)、[平滑增量 (3)–(5)](../../20261211-ising-c4-02-entropy/review/window.md) 的候选上游。下文先将平滑增量用于单条切线，不用全轨道的伸缩。再接 06 [同号环核 (1)–(2)](../../20261211-c4-06-exterior-response/invariant/annulus.md)。未预设切线内尺度律。

## 一条切线

在翻号偶的内部空间，$M>0$ 是质量，$S$ 是有号整数自旋，取 02 的方向。正长度 $\Lambda>0$ 上的 $Z$ 以平方对位置概率 $\mu$ 给权 $\tau$。写
$$
 \begin{aligned}
 N_v&=(1-\mu(e^{ivx}))Z,\qquad Y_v=\mathscr R(v)N_v,\qquad
 D_v^2=1+M^2/v^2,\qquad v>0,\\
 L_v&=-\frac{2MS}{v^2+M^2},\qquad
 C_v=\frac{v^2-M^2}{v^2+M^2},\qquad
 B_f(v)=\langle f(L_v)D_vY_v,C_v f(L_v)D_vY_v\rangle .
 \end{aligned}
$$
$f\in C_c^\infty((0,\infty))$ 非负。在每行自旋上，$L_v$ 对 $M\mapsto v^2/M$ 不变，$C_v$ 反号。因而 $B_f(v)$ 是在同一个有号角窗中读出的两支质量之差。也可把 $Y_v,L_v$ 一并换成 $N_v,-L_v$。令
$$
 U_f(q)=\int_0^\infty e^{-t} B_f(qt)\,dt,\qquad
 k(s)=\frac{s^2}{(1+s^2)^2}.
$$
有逐条定量式
$$
 \boxed{\begin{aligned}
  D_f(q)&=\int\!\iint f(x)f(z) k(q(x-z))\,d\mu(x)d\mu(z)\,d\tau\\
        &=-\frac{q}{4}\, U_f'(q)+O_f(q^{-1}\log^2(2+q)),\qquad q\ge2.
 \end{aligned}}                                                    \tag{1}
$$
系数一致于实际切线。特别 $qU_f'(q)\le C_f q^{-1}\log^2(2+q)$，却没有同阶的负向界。恰有
$$
 \boxed{\begin{aligned}
  U_f(\infty)&=\int \mu\big(f(x)^2(2\mu\{x\}-1)\big)\,d\tau,\\
  U_f(q)-U_f(\infty)
        &=2\int\!\iint_{x\ne z}\frac{f(x)f(z)}{1+q^2(x-z)^2}
                              \,d\mu(x)d\mu(z)\,d\tau
                  +O_f(q^{-1}\log^2(2+q)).
 \end{aligned}}                                                    \tag{2}
$$
位置可含任意原子。无须条件于两个位置来自不同的孤立原子。

## 只取平滑增量的一个分量

令 $K_v=\mu(e^{ivx} f(x))Z$，$a_f=\int\mu(f^2)d\tau$。先证
$$
 \begin{aligned}
   \|K_v\|^2&=\|f(L_v)Y_v\|^2+O_f(v^{-1}\log(2+v)),\\
   \|f(L_v)D_vY_v\|^2&=a_f+O_f(v^{-1}\log(2+v))
                                      \qquad(v\ge2).                \tag{3}
 \end{aligned}
$$
取 $f(x)=\int\eta(s)e^{isx}ds$，有 $\int\eta=0$。在 $\int\eta(s)(M N_{v+s}/(v+s),N_{v+s})\,ds$ 中，第二分量精确为 $-K_v$。两分量合起来的范数平方精确为 $a_f$，见 02 [逐纤维内积 (6) 前](../../20261211-ising-c4-02-entropy/balance/spin.md#正负参数上的精确内积)。具体地，单条切线上使用
$$
        B_X(u)=\int\mu(1-\cos(ux))d\tau
$$
代替全轨道的 $B|u|$，两个独立单边项均被 $\int\eta=0$ 消去，差变量一项以反射给所需积分。因 $f$ 离零，二次范数一致有界。

02 平滑增量稿 (3) 的局部近似也适用单纤维。为明确误差阶，记 $A_v=(M Y_v/v,Y_v)$。所引离零导数给 $\|\partial_p^j A_{vp}\|\le C_j\sqrt v$，而投到 $L_v$ 的任一固定离零紧窗后至多 $C_j\log^j(2+v)$，$3/4\le p\le5/4$，$j\le2$。先在两分量上作 $\mathscr R(v)$。在 $|s|\le v/4$ 将振幅 $A_{v+s}$ 展开到一次，积分后余项 $O_f(v^{-3/2})$。转动相位为
$$
       e^{i L_v s_v(s,w)},\qquad
        s_v(s,w)=\int_0^s\frac{du}{1+2wu/v+wu^2/v^2},\qquad
        w=D_v^{-2}.
$$
按平滑增量稿 (5)，换元后 $s^j\eta(s)$ 的积分算子等于 $i^{-j}f^{(j)}(L_v)$ 加 $v^{-1}$ 倍一个支在同一紧窗的有界乘子及 $O_f(v^{-2})$，$j=0,1$。所以一次振幅只付 $C_f v^{-1}\log(2+v)$，余尾用 $\|A_u\|\le C\sqrt{|u|}$。这将所取两分量同时近似为 $f(L_v) A_v$，误差至多 $C_f v^{-1}\log(2+v)$。取第二分量及两分量和分别得 (3)。此处若对每个移频单用 $O_f(v^{-1/2})$ 近似，会损失所需的严格磁余幂。

因 $C_v=2D_v^{-2}-1$，从 (3) 得
$$
          B_f(v)=2\|K_v\|^2-a_f+O_f(v^{-1}\log(2+v)).                \tag{4}
$$
在 $0<v<2$，三项分别一致有界，由 $a_f$ 及 $\|D_v Y_v\|^2\le C v$ 即得。

## 去掉精确同点

$\|K_v\|^2$ 是 $f(x)f(z)d\mu(x)d\mu(z)d\tau$ 对差变量在频率 $v$ 的余弦变换。该测度有限，由 $a_f$ 控制。对 (4) 作 $v=qt$ 的指数平均，$t\le2/q$ 花 $O_f(1/q)$，余段误差为 $O_f(q^{-1}\log^2(2+q))$。因
$$
      \int_0^\infty e^{-t}\cos(ts)\,dt=\frac1{1+s^2},
$$
支配收敛并取掉精确同点即得 (2)。对 $U_f$ 的导数，先换元 $t=v/q$ 再对密度求导，得
$$
      -q U_f'(q)=\int_0^\infty(1-t)e^{-t}B_f(qt)\,dt .
$$
对该式直接代入 (4)，同一误差阶有效。核的总量为零，余弦变换为 $2 k(s)$，得 (1)。没有微分 (2) 的误差项。

## 两个出口

写 $m_q=\sqrt{K_X(1/q)/q}$，$m_q^4\lesssim q^{4\beta-2}$，$4\beta-2<1$。06 的盒取 $I_0\Subset(0,\infty)$，使 $f\ge1$ 于 $I_0$。若磁线段内段缺陷非零，则对 06 采用的任一固定阶系数 $c_j$，每当 $|1-c_j(X^{[q]})|\ge\varepsilon$ 且 $q$ 充分大时，
$$
 \boxed{\qquad
     -q U_f'(q)\ge c_\varepsilon m_q^{-4},\qquad
             U_f(q)-U_f(\infty)\ge c_\varepsilon m_q^{-4}.
       \qquad}                                                      \tag{5}
$$
确实 06 环核 (2) 右侧的必要质量由 $D_f(q)$ 上盖，且 $k(s)\le(1+s^2)^{-1}$。因此对这个 $f$ 只要沿一列有 $m_q^4(-q U_f'(q))\to0$，就迫使该列上每个固定阶系数趋于一。

另一方面，若 $U_f(q)-U_f(\infty)\le C q^{-a}$ 对某个 $4\beta-2<a<1$ 成立，则
$$
     \int (\mu\otimes\mu)\{x,z\in I_0:0<|x-z|\le h\}\,d\tau
                                     \le C' h^a .                   \tag{6}
$$
取 $q=1/h$ 在 (2) 下盖被积函数即可。这给 06 [大自旋逃逸](../../20261211-c4-06-exterior-response/invariant/escape.md)和 t16w [单位磁波的必要质量](../../20261211-conformal-locality/marginal/critical.md)的严格异点前件。尚未对实际角谱证明该上盖。
