# 游走轨道的正平均和单腿体迹能量

用[体迹表示 (1)–(7)](bulk.md)、[片内误差 (1)–(2)](local.md)、[线性判据 (1)](linear.md)及其候选输入。关于轨道测度 $m$，采用 [07 全轨道稿 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md) 的构造和 [05 平衡稿 (1)–(4)](../../20261211-ising-c4-05/energy/balance.md) 的推广。只在本页假设 C 失败，故可取 $m$ 支在没有尺度律的实际归一磁切线上，满足 $\int b_X(1)\,dm=1$。允许总质量无穷。仍未独立复核排慢漂移等长链。

## 共同上盖

以下 $g(1)=1$。采用 [05 平衡 (3)](../../20261211-ising-c4-05/energy/balance.md) 的非负有界函数 $D(X)$。若已有非定常不变概率则可取 $D=1$。在所有情形 $\int D\,dm<\infty$，而且可按[体迹稿](bulk.md)取 $a_X(s)=D(\sigma_{\log s}X)\le C\max(s^\zeta,s^{-\zeta})D(X)$，其中 $\zeta>0$ 可充分小。现在把共同参考窗改为二维标准高斯密度 $\phi$，$\phi_s(x)=s^{-2}\phi(x/s)$。写
$$
 \begin{gathered}
   F_X(u)=E[\xi(\phi_{e^u})^2],\qquad F_X=F_X(0),\qquad
   \lambda_X=-\frac{F_X'(0)}{2 F_X},\\
   R_X(f)=V(f)-\lambda_X\xi(f),\qquad
   H_X=\frac{\|R_X(\phi)\|_2^2}{F_X}.
 \end{gathered}
$$
则对任意实 Schwartz 窗 $f$，
$$
           \boxed{\quad \|R_X(f)\|_2\le C_f D(X),\qquad
                        |\dot\lambda_X|\le C D(X).\quad}          \tag{1}
$$
点表示沿坐标放大 $\sigma_u$ 的导数。$C_f$ 受有限个 Schwartz 半范数控制。

确实先保持体迹稿原有的紧支参考 $\phi_0$，记校准系数为 $\lambda_X^0$。平移协变使其 (2)–(3) 对所有平移后的单位片同样成立。对 $f$ 按单位片光滑分割，有限阶半范数的片和可用 Schwartz 半范数上盖；故该两式及 (1) 第三行都推广到 Schwartz 窗。体迹稿中的 $\mathcal P_X$ 从 $\phi_0$ 改为 $\phi$ 时，先对 $\xi(\phi)$ 作一次投影，$\|\xi(\phi)\|_2$ 及其倒数一致有界。原始磁场被新投影消去，故所得三式仍成立。特别 $\lambda_X=E[\xi(\phi)V(\phi)]/F_X$，按[单磁腿导数 (3)](velocity.md)。

对固定实 Schwartz 窗 $f,g$，用
$$
                     M_{f,g}(X)=E[\xi(f)\xi(g)]/F_X .
$$
按磁腿导数作商微分，
$$
       \dot M_{f,g}(X)
         =-\frac{E[R_X(f)\xi(g)+\xi(f)R_X(g)]}{F_X}.                \tag{2}
$$
分母的导数已计入 $\lambda_X$。$\lambda_X=-M_{B_x\phi,\phi}(X)$，$B_x\phi=-\operatorname{div}(x\phi)$，于是有 (1) 第二式。特别各阶在固定有界 $u$ 区间的相应导数也可由同样的有限组窗矩计算。

对有限个这类 $M_{f,g}$ 的任意 $C^1$ 函数 $M$，有
$$
                       \int\dot M\,dm=0 .                          \tag{3}
$$
对所有窗及 $\phi$ 同时作光滑大截断。截断以后用 [05 平衡稿 (1)–(2)](../../20261211-ising-c4-05/energy/balance.md)，其紧支面窗允许重叠，可先除以该稿的固定分离参考二点再相除。用 (1) 及 (2) 的分母换元，截断后的商导数同样由 $C D(X)$ 上盖，因各截断窗在 Schwartz 拓扑一致有界且分母有统一下盖。由支配收敛即有 (3)。只靠不变性对无穷测度未必能做这一步。

## 点窗预测的可积控制

设 $\psi$ 为任意非负光滑紧支概率窗，$P_s$ 为给出中心在零的半宽 $s$ 方片记录后的条件期望。对 $h\ll s$ 有
$$
 \boxed{\quad
   \|(1-P_s)V(\psi_h)\|_2
                 \le C_\psi D(\sigma_{\log s}X)\sqrt{h/s}\,g(h).
 \quad}                                                            \tag{4}
$$
这里 $\psi_h=h^{-2}\psi(\cdot/h)$。取 $s=1$ 即可，其余用长度换元，磁场单位乘 $g(s)$。在[体迹稿 (1)](bulk.md) 第三行作用 $1-P_1$，所有磁倍数项都为零。把其中体迹高度记为 $v$。按该稿 (4)–(5)，$r\gtrsim v$ 的档有代价
$$
     C_\psi a_X(v)(v/r)^{p-1}\min(1,r^p)
          \begin{cases}
           g(r),&r<h,\\
           (h/r)^{1/2}g(h),&r\ge h .
          \end{cases}
$$
这里在 $r\ll h$ 时可逐个半宽 $c r$ 的端点片使用补外表界，然后按窗的质量求和。取 $\zeta<\min(p-1,1/2)$，先积 $0<v\lesssim r$，费用至多 $C D(X)\max(r^\zeta,r^{-\zeta})$ 乘其余因子。$r\ge1$、$h\le r<1$ 时按二幂直接求和，$r<h$ 时以 $g(r)\le C(h/r)^\beta g(h)$，得到 (4)。

所以存在一枚固定 $s>0$，使
$$
       0<\liminf_{h\downarrow0}\int
         \frac{s\|(1-P_s)V(\psi_h)\|_2^2}{h\,g(h)^2}\,dm(X)
              \ \le\ \limsup_{h\downarrow0}\int
         \frac{s\|(1-P_s)V(\psi_h)\|_2^2}{h\,g(h)^2}\,dm(X)<\infty .
                                                                    \tag{5}
$$
上盖用 (4) 与 $m$ 的伸缩不变性。下盖用[片内误差 (2)](local.md)：对每条无尺度律切线及足够小的 $s$ 都有逐点正下极限。$s$ 取二幂列可选出一枚在正测度子集有效，应用 Fatou。为免下极限的可测性问题，可先取 $h$ 有理，因为 $V$ 对测试连续。各范数对 $X$ 的可测性也可只用[单磁腿 (1)](velocity.md)和磁柱多项式的可数稠密族，分别对整面及片内求最优线性组合的平方投影值。

## 弱交换差的严格正平均

取 [t13v 弱交换差 (3)–(5)](../../20261211-ising-kac-fold/generator/commutator.md) 的实导子及该稿的记号，按[共同代数 (3)](common.md) 和[单磁图收敛 (1)](contact.md)，这也是 $[A,Q]$ 与 $2[B_i,Q]$ 的单磁腿取值。置
$$
  Z_X(u)=\|V(\phi_{e^u})\|_2^2-\tfrac14 F_X''(u),\quad
  \mathcal C_X=\sum_{i=1}^2\big(
       \langle\mathsf D\xi(\phi),\mathsf K_i\xi(x_i\phi)\rangle-
       \langle\mathsf K_i\xi(\phi),\mathsf D\xi(x_i\phi)\rangle-
       \langle\xi(\phi),\mathsf K_i\xi(x_i\phi)\rangle\big).
$$
这里 Schwartz 窗的导子取值只用两行磁窗表达或其闭包。正高度图收敛若用到 Schwartz 窗，也可由平移后单位片的同一估计获取，随片位置只多二次多项式。则各积分绝对收敛，且
$$
 \boxed{\begin{aligned}
        \int \frac{Z_X(0)}{F_X}\,dm(X)&=\int H_X\,dm(X)>0,\\
        \int \frac{\mathcal C_X}{4F_X}\,dm(X)
                  &=\int (1-\lambda_X)H_X\,dm(X)>0 .
 \end{aligned}}                                                     \tag{6}
$$
这两条都使用同一份 $m$，可容许单条切线有相反符号。

确实由定义
$$
          Z_X(0)/F_X=H_X+\tfrac12\dot\lambda_X .
$$
$H_X\le C D(X)^2$，并且 $H_X>0$ 对每条无尺度律的切线成立，按[单窗判据](linear.md)。$Z_X(0)/F_X$ 属于 $L^1(m)$，故首式由 (3) 得出。以 $z(X)=Z_X(0)/F_X$，则
$$
                   Z_X(u)=F_X(u) z(\sigma_u X).
$$
由 t13v 公式 $\mathcal C_X=2(Z_X'(0)+2 Z_X(0))$，即
$$
             \mathcal C_X/(4F_X)=\tfrac12\dot z+(1-\lambda_X) z .
$$
为取无穷测度下的导数平均，需核对 $|\dot z(X)|\le C D(X)$。$H_{\sigma_u X}$ 可直接用同一 $X$ 的
$\|V(\phi_{e^u})-\lambda_{\sigma_u X}\xi(\phi_{e^u})\|_2^2/F_X(u)$ 表示，导数用 (1)、(2) 对有限组固定窗即可。$\ddot\lambda_X$ 是若干 $M_{f,g}$ 的光滑函数的轨道导数，亦可用 (1)、(2)；所有这些导数在有界 $u$ 上由 $C D(X)$ 上盖。由于 $z\in L^1(m)$，不变性及支配收敛给 $\int\dot z=0$。而 $(1-\lambda_X)\dot\lambda_X$ 用 (3) 得零。最后由 [t13v 损失稿 (4)–(5)](../../20261211-ising-kac-fold/generator/loss.md)，
$$
             1-\lambda_X=
         \frac{\langle\xi(\phi),|p|^2 A^{-2}\xi(\phi)\rangle}{2F_X}>0.
$$
严格性只需非零水平动量上的磁谱。故次式也严格正。

## 只用相隔正高度的体迹

取 $\mathcal P_X$ 以本页高斯窗定标。令 $W_t,C_s$ 如体迹稿，$U_t=(\mathcal P_X W_t)(\phi)$。由[体迹稿 (2)](bulk.md)，有
$$
 \begin{aligned}
  U_t&=\int_t^\infty(1-t/s)(\mathcal P_X C_s)(\phi)\frac{ds}s,\\
  \|U_t-R_X(\phi)\|_2&\le C t^\epsilon D(X),\qquad 0<t\le1 .
 \end{aligned}
$$
这里可在 $s\le t$、$t<s<1$ 及 $s\ge1$ 分别积分，$\zeta$ 取小于体迹稿的 $\gamma$。于是
$$
     \int\frac{\mathcal C_X}{4F_X}\,dm(X)
           =\lim_{t\downarrow0}\int
                 \frac{1-\lambda_X}{F_X}\|U_t\|_2^2\,dm(X).        \tag{7}
$$
固定 $t$ 的可测性可先按有限几何及磁窗逼近表示：正高度应力的分离配对与条件预测取同题的可数窗实现；也可对右式改取 $R_X(\phi)$ 的可测版本及确定误差上盖，按上、下积分夹逼。后一路只使用 $V$ 的磁矩公式与范数逼近，不要求给不同切线的壳代表选一份联合实现。

(6)–(7) 仍未得到阻止严格正平均的独立上界。尤其未对两次导子的无界乘积交换次序。
