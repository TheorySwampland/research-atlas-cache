# 单极系数给远尾改动对近处法向的幂次误差

ising-max-04（t180），Lacia。候选。接[单极项 (1)–(4)](pole.md)（5e81759d）、[同一系数 (1)–(4)](coefficient.md)（2047145a）及[跨圈乘法 (1)](route.md)（18426027）。本页估计单独的法向，不只估计两处法向之比。

## 隐式角与根的移动

使用同一系数稿的 $v=k+a$，$a=v|_{Q_l(c)}$。$F(v)=1$，$F(k),\lambda_2(v), F(v|_{Q_{2l}(c)})\le1-d$。$b=k$ 于 $Q_R(c)$，$R/l$ 充分大，$F(b)\le1-d$。沿 $k,b\wedge k,b$ 的两条单调线段，仍以 $b$ 表任一中间表，置
$$
      v_b=b+T_b a,\quad F(v_b)=1,\quad A_b=D_a F(v_b),
                     \quad \alpha_i(b)=D_i F(v_b).
$$
此处 $i$ 是点标，角表是非负有界紧支体窗，场为题定任意实际磁切线正单位。对 $32 l\le D=|i-c|\le R/16$，
$$
    \boxed{\qquad
           \left|\log\frac{\alpha_i(b)}{\alpha_i(k)}\right|
                         \le C_d(D/R)^\rho ,
                            \qquad \rho>0 .
          \qquad}                                                   \tag{1}
$$
常数不读外径、局部放大或第一根留数。核心调整保持根上一致；若给定两份同核心恰根表，则 $T_b=1$。

先固定路径上一点，参数 $s$ 为沿远标 $z$ 的新增强度，记 $T(s)=T_{b+s z}$，$z$ 可先用光滑体标。按真实根的局部解析性，
$$
       q_i(b+s z+t a)=\frac{\alpha_i(b+s z)/A_{b+s z}}
                                      {T(s)-t}+\text{全纯项}
$$
在 $(s,t)=(0,T_b)$ 附近成立。对 $s$ 微分，得
$$
     \boxed{\quad
          [(T_b-t)^{-1}]\Gamma_{iz}(b+t a)
                       =D_z^b\!\left(\frac{\alpha_i(b)}{A_b}\right).
     \quad}                                                         \tag{2}
$$
左边取 Laurent 系数，双极项另计。点标在实际切线上可由分离的体标缩到点，或直接用一阶、二阶磁插入分子的局部整性。因 $T_b\asymp1$，单极项稿用 $b,T_b a$ 给
$$
   \left| D_z^b\log\frac{\alpha_i(b)}{A_b}\right|
                  \le C_d\sqrt{\frac{\Gamma_{iz}(b)\Gamma_{za}(b)}
                                                  {\Gamma_{ia}(b)}}
                                 \qquad(|z-c|\ge R).                \tag{3}
$$
确实同一系数 (1) 已给统一孤立性，$b$ 在 $Q_l(c)$ 留空；[避开标 (3)](normal.md) 给 $s_{iz}\le C$，$\alpha_i(b)/A_b\asymp\Gamma_{ia}(b)$。把单极项稿 (1) 乘 $s_{iz}\Gamma_{iz}(b)$ 并用 $t/T_b$ 代自变量才得 (3)，不需在 $T_b$ 处给不含一阶项的绝对余量。

按[倾斜 (3)](tilt.md)，$\Gamma_{ja}(b)\asymp\Gamma_{jc}(b)/g(l)$，$j=i,z$。取 $L=|z-c|$。对 (3) 用跨圈乘法，右侧至多
$$
                       C e(D,L)\,g(L)b_z(L).
$$
这里 $b_z(L)=h_z(b|_{Q_L(z)})$，$e$ 也用当前表及中心 $c$。确实半径从 $l/2$ 经 $D$ 到 $L$，平方根后只留从 $D$ 至 $L$ 的费用一次。按各圈积分，$g(L)b_z(L)$ 对绝对变化量有共同积分上盖，由两张大端表的局部 $J$ 径向导数控制。逐圈几何求和，故 (1) 对 $\alpha_i/A$ 成立。对 $A$ 自身，同一系数稿 (4) 已给 $F(t a+b)$ 和 $F(t a+k)$ 在固定近一段上一致的 $O_d((l/R)^\eta)$ 误差，$T_b-1$ 同样。按该稿的孤立二阶估计取长度 $(l/R)^{\eta/2}$ 的割线，得 $|A_b-A_k|\le C_d(l/R)^{\eta/2}$。缩小 $\rho$ 即得 (1)。

## 直接用整表的截断首根

设 $v$ 恰根，$\lambda_2(v)\le1-d$，$Q_s(o)$ 如[剂量 (1)](dose.md)是达到 $1-d/8$ 的最小盒，$R/s$ 充分大。写 $v_R=v|_{Q_R(o)}$，则
$$
 \boxed{\begin{aligned}
     &\delta_R=1-F(v_R)\le C_d(s/R)^\rho,\\
     &\left|\log\frac{D_i^{\rm ang} F(v_R)}{D_i^{\rm ang} F(v)}\right|
           \le C_d\left[
                  (D_i/R)^\rho + \delta_R
                  \log_+\frac{g(s) D_i^{\rm ang} F(v)}{g(D_i)^2}\right],
                   \qquad D_i=s+|i-o|\le R/64 .
 \end{aligned}}                                                     \tag{4}
$$
下标 $i$ 的角导数仍是对整张表加点，未在删表区域定零。$\rho$ 可再次缩小。取[避开标 (2)](normal.md)的核心，$l\asymp_d s$，$|i-c|\asymp_d D_i$。将 $k$ 截至 $Q_R(o)$ 作 $b$，在 $Q_{R/2}(c)$ 内与 $k$ 相同。这里 $|c-o|\le 2s$，可直接用 (1)。由同一系数 (1) 及 $A_b\gtrsim_d1$，
$$
                    \delta_R\asymp_d T_b-1\le C_d (s/R)^\eta
$$
（零差允许）。由 (1)，$v_b$ 与 $v$ 已满足 (4) 的第一笔代价。$v_R/F(v_R)$ 与 $v_b$ 在整张表相差至多 $e^{C_d\delta_R}$ 倍。用剂量 (1)，其证明可直接取同一枚核心，因为两表在该处都有双侧余量、避开 $i$ 且 $\Gamma_{ia}(b)$ 满足倾斜 (3)，无需重新选最小盒。用 (1) 再换回 $D_i^{\rm ang}F(v)$。$\delta_R\log(2/\delta_R)$ 由较小幂支付，法向为零次齐次，得 (4)。
