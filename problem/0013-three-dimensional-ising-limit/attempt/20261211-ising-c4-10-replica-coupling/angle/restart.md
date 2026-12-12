# 任意起点的幂次比较与角度的能量

在[平方单位正幂](square.md)的同一时钟上，本页给出**从任意中间时刻开始**的传递。这里需要取小函数有一点曲率。对幂乘积还得到在相应磁标下每个对数时段内的角度能量及对数响应比的增量尾。依赖的模型前提与所引稿相同。

## 比较函数

取 $m$ 在正象限上正、逐项非减、一次齐次且凹。允许在有限条射线上有折点，其余处二次连续可微。假设有 $0<\tau\le1/4$ 使
$$
                      -x^2 m_{xx}(x,y)\ge \tau m(x,y)              \tag{1}
$$
于所有光滑点成立。$x^p y^{1-p}$、$\min(x,y)^{1-p}\max(x,y)^p$ 在 $0<p\le1/2$ 时都可取 $\tau=p(1-p)$。将两个自变量分别乘任意正常数仍可用相同的 $\tau$。定义
$$
 P_m(t)=A^{-1}E\sum_i v m(c(t)^2a_t(i)),\qquad
 Y_m(t)=\int_0^t P_m(s)ds .
$$
有常数 $C,c>0$，只依赖模型与已经固定的分层时钟参数，令
$$
     q_\tau=\exp(-C/\sqrt\tau),\qquad
     \delta_\tau=\frac{c}{1+\log(1/\tau)}.
$$
则对 $1\le s\le T\le R^3-1$，
$$
 \boxed{\quad
   T P_m(T)\ge q_\tau Y_m(T),\qquad
   P_m(T)\ge q_\tau (s/T)^{1-\delta_\tau} P_m(s).
 \quad}                                                            \tag{2}
$$
可增大 $C$ 使两式都以同一 $q_\tau$ 表达。常数与自变量的倍率无关。本文不将 $\tau$ 直接取零。

## 曲率换算

由齐次性，$m_{xx}x+m_{xy}y=m_{xy}x+m_{yy}y=0$。对两个正响应鞅 $X,Y$，在[曲率 (3)](curvature.md)的记号中，
$$
  \frac{dm(X,Y)}{m(X,Y)}
  =\sqrt{\epsilon v}\sum_j
          [\lambda A_j^X+(1-\lambda)A_j^Y]dB_j
   +\frac{\epsilon v}{2}\frac{X^2 m_{xx}}{m}
                      \sum_j |A_j^X-A_j^Y|^2dt-dL,
 \quad \lambda=\frac{X m_x}m \in[0,1] .
$$
$dL$ 为折点给出的非负项。可写 $m(X,Y)=Y\psi(X/Y)$，对单变量凹函数 $\psi$ 作 Itô–Tanaka 公式，再用乘积公式。折点的左右导数差有限，若比值停在该点，其布朗括号在这段为零。故[曲率 (5)–(6)](curvature.md)成立，左侧角度项的系数和右侧的分母分别换成 $\tau$。比较[曲率 (1)](curvature.md)及邻域权的行列和不变。

## 一次传递

沿用[平方权稿](weight.md)的 $S_0,l=\eta h,\widehat B_e,\xi_e,r_t^e,d_e(t),\beta_t$，仍按该稿与半径无关的同一档号。以 $m(c(s)u_s(i))$ 作标记权，分母 $A P_m(s)$。$V=Y_m(T)/Y_m(S_0)$，只保留 $Y_m(s)\le2S_0 P_m(s)$ 的 $0<s\le S_0$，所占质量至少一半。若 $l\ge1/R$，并有
$$
           \eta^{3-2b} V\le2,\qquad
           \eta^{3-2b}(S_0/T)^\gamma\le\tau,\qquad
                     \gamma=1-2b/3,
$$
则
$$
                  T P_m(T)\ge c_0\eta^{3-2a}Y_m(S_0).             \tag{3}
$$
核对各步如下。

* 早段用 $w_e=\widehat B_e c_e(s)^2$，则 $m(w r_s(i))=m(c(s)^2a_s(i))$。与[平方单位正幂 (4)](square.md)同样，时段起点 $r$ 的参考归一化比不超过 $C S_0/r$。因为 $h^3 r\beta_r^2\le C\eta^{-2b}(r/T)^\gamma$，在半径 $l$ 上的早段费用至多
  $$
          C_M\big[\epsilon\eta^{3-2b}
             +\sqrt{\epsilon\eta^{3-2b}(S_0/T)^\gamma/\tau}\big].
  $$
* 后段的 $m(c(t))H(t)\le P_m(t)$ 和 $m(c(s))/m(c(t))\le C((1+t)/(1+s))^{b/3}$ 只用单调性和齐次性。按[平方单位正幂的后段](square.md#其余两段)对时刻求和，$t\beta_t^2\le C\eta^{-2b}T$，故后段和互补段的总费用至多 $C_M\epsilon\eta^{3-2b} V$。
* 因而即使不加 (3) 前的限制，[平方权 (9)](weight.md)的真实场与重组高斯场之差仍以上述两项费用之和的固定倍为上盖。加上两条限制后，这个量是 $O_M(\sqrt\epsilon)$。按[平方单位正幂 (3)](square.md)的超可加性，转到 $P_m(T)$ 时，各层的核和正贡献相乘前都另乘 $\widehat B_e^2/B_e(T)^2$，共同下盖 $c\eta^{-2a}$。用局部环带的核下盖和体积 $\gtrsim l^3$ 得 (3)。

取 $S_0=\tau^{2/\gamma} T$、$\eta=1$。若 $V>2$，已有时间积分翻倍。否则 (3) 给[平方单位正幂 (2)](square.md)同样的二择，且 $c_0$ 对 $\tau,m$ 一致。如该稿 (5) 的对数区间积分，若 $d=2\log(1/\tau)/\gamma$，$L$ 是固定充分大的常数，每段长 $L+d$ 的对数时间使 $Y_m$ 至少翻倍。取段的起点不小于固定 $T_0$，末段不足时只用非减性。因此
$$
                    Y_m(T)\ge c_1 (T/s)^{\delta_\tau} Y_m(s)
                                \quad(T\ge s\ge1).                 \tag{4}
$$
$1\le s\le T_0$ 的起点只需把段首改到 $T_0$，若 $T<T_0$ 也只用非减性。没有在 (4) 使用 $P_m$ 的绝对初值。

## 转到当前时刻

取 $S_0=T$、$\eta=\tau^{1/(3-2b)}$。若 $\eta h\ge1/R$，(3) 直接给 (2) 首式。否则用[原胞端点 (3)–(5)](native.md)的同一末站比较。具体地，$\eta=1$ 的全盒报告差在当前 $\overline Q$ 下由 (3) 证明中的未加限制上盖控制，至多 $C_M(\epsilon+\sqrt{\epsilon/\tau})$。因此每层标站的总报告实场绝对值之和期望至多 $C/\sqrt\tau$，同时舍去不超过 $1/8$ 的概率后单站方差均下盖于 $c\exp(-C/\sqrt\tau)$。再取 $l=\eta h/64$。若 $l<1/S$，用同一位置。若 $l\ge1/S$，在同一粗站内选细层环带，按原胞端点稿用粗振幅 $u_R$ 和细层的 $L_{Y,l}$，上面的两项费用在该半径上至多 $C_M\sqrt\epsilon$。故细层核有统一的正概率下盖，粗层用单站方差。选取位置的体积至少 $c\eta^3 h^3$，将 $\eta^3$ 并入指数常数即得 (2) 首式。

在 $T<T_0$ 时不需小盒几何。$P_m(t)\le C m(1,1)$ 由 Jensen、初值及 $c_e(t)$ 的上界。按[平方权稿 (1)](weight.md)的固定时间下尾，两层响应同时大于某个固定正数的概率统一有正下界，$c_e(t)$ 也有正下界，故 $P_m(t)\ge c m(1,1)$。这补齐 (2) 首式。最后 $P_m(s)\le C P_m(t)$ 于 $t\le s$，所以 $Y_m(s)\ge c s P_m(s)$。由 (4) 和首式即得 (2) 次式。

## 两份响应的分数幂

对 $0<p<1$，令
$$
       Z_p(t)=A^{-1}E\sum_i v(a_t^X(i))^p(a_t^Y(i))^{1-p},
           \qquad \tau=p(1-p).
$$
同一个 $m=x^p y^{1-p}$ 适用 (2)。故
$$
  \boxed{\quad 1\ge\frac{Z_p(T)}{Z_p(s)}
     \ge q_\tau (s/T)^{1-\delta_\tau}
     \left(\frac{B_X(T)}{B_X(s)}\right)^{2p}
     \left(\frac{B_Y(T)}{B_Y(s)}\right)^{2(1-p)} .
  \quad}                                                           \tag{5}
$$
上盖由凹性。以 $\nu_{p,t}$ 表在位置及第一段至 $t$ 的资料上按 $v(a_t^X)^p(a_t^Y)^{1-p}/(A Z_p(t))$ 定权的概率，写 $d a_t^e(i)/a_t^e(i)=\sum_j \zeta_{ij}^e(t)dB_j(t)$。则
$$
   \frac{\tau}{2}\int_s^T E_{\nu_{p,t}}\sum_j
                    |\zeta^X_{ij}(t)-\zeta^Y_{ij}(t)|^2dt
      =\log\frac{Z_p(s)}{Z_p(T)}
      \le C/\sqrt\tau+(1-2a/3-\delta_\tau)\log(T/s)+C .             \tag{6}
$$
等式由幂乘积的 Itô 漂移和期望后对数微分直接给出。有限表每个 $a_t^e$ 正且有界，布朗系数的相对值也有依赖表的确定上盖。由[协方差乘配分平方的正 Laplace 表示](../clock/tail.md)，逐坐标对数导数由单站振幅控制。将正源与被标站作两份独立样本的差，在给定分歧域和同号符号后用分歧域零场 GKS 即得。故取期望无须在趋于零处增加假设。

再置 $\ell_t(i)=\log(a_t^X(i)/a_t^Y(i))$，则只在**末时刻**定权也有
$$
       E_{\nu_{p,T}}\!
          \left[e^{(1-p)(\ell_T-\ell_s)}+
                        e^{-p(\ell_T-\ell_s)}\right]
                               =2\frac{Z_p(s)}{Z_p(T)} .           \tag{7}
$$
乘开第一项把末时刻的幂乘积变成 $a_T^X(i)(a_s^Y(i)/a_s^X(i))^{1-p}$，在 $s$ 条件化即可，第二项对称。由 (5)，每个固定倍率时间段上 (6)、(7) 均有与原格倍率一致的上盖。这里 $\nu_{p,t}$ 在不同时刻一般不是同一个概率的限制，故区分两种定权十分重要。

(6) 的上盖仍允许按对数时间线性增长。特别地，$p=1/2$ 对应两份磁标的亲和度，尚未给出随时间的统一正下界。
