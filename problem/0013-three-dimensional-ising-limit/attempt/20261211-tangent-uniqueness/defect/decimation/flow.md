# 热浴的单向输运保持容量振幅

取[扩集稿](shield.md)的原格，$A\subset S$，$N=|S|$。在两份独立原格上直接取自旋边际 $\mu$，读数为
$$
         x=(\sigma_i,\tau_{ki})_{i\in S}\in\{-1,1\}^{2N}.
$$
两层各自使用正方向。以 $A(x,y)$ 表第一或第二层有变化的位置集，$d(x,y)=C(A(x,y))$。$C$ 为[全正硬钉磁荷](../capacity.md)，它单调、次可加，空集为零，非空集上至少为一。因此 $d$ 是距离。用 $\operatorname{Lip}_d$ 表此距离下的 Lipschitz 常数。以下只须 $B=\max_{i\in S}\sum_{j\ne i}G(i,j)$ 为足够小的固定常数，$k\ge1$ 任取。常数依赖模型。

**结论。** 若正密度 $h$ 逐坐标递增，$E_\mu h=1$，$\operatorname{Lip}_d(\log h)\le1/\sqrt N$，则存在 Markov 核 $T_h$，把 $\mu$ 送到 $h\mu$，满足
$$
 \boxed{\quad
       T_h(x,\{y:y\ge x\})=1,\qquad
       \operatorname{Lip}_d(T_h f)\le C_0\operatorname{Lip}_d(f).
 \quad}                                                             \tag{1}
$$
对于递减的 $h$，位移改为 $y\le x$，其余相同。这里不要求 $h\mu$ 自身有正关联性。$T_h$ 也不要求对两种输入保序。以下在原格的**有限表边际**上证明。

## 热浴与二次梯度

用 $j$ 表单个坐标，$p_j(x)$ 为给定其余坐标时 $j$ 取正的概率。写 $\Delta_j f=f(x^{j,+})-f(x^{j,-})$，
$$
        L f=\sum_j [P_j f-f],\qquad
           P_j f(x)=p_j(x)f(x^{j,+})+(1-p_j(x))f(x^{j,-}).
$$
各 $p_j\in[\nu,1-\nu]$，有固定 $\nu>0$。它们递增，且 $a_{ji}=\|\Delta_i p_j\|_\infty$ 有行和、列和至多 $C B$，$a_{jj}=0$，因[共同实场差比较](../../box/posterior.md)及细层滑动幂。

先考虑任一形如 $L$ 的生成元 $K$，只需同一有限能量及 $a$ 行列和小，不要求可逆或保序，坐标数任意。令 $P_s^K=e^{sK}$，$u=P_s^K f$，$W(u)=\sum_i|\Delta_i u|^2$。有固定 $c,C>0$ 使
$$
        W(P_s^K f)\le e^{-cs}P_s^K W(f),\qquad
        \sqrt{W(P_s^K f)}
             \le r(s)\sqrt{P_s^K f^2},\qquad
                  r(s)=C(e^{cs}-1)^{-1/2}.                       \tag{2}
$$
确实，$\partial_s\Delta_i u=K\Delta_i u-\Delta_i u$ 再加上
$$
                 \sum_{j\ne i}\Delta_i p_j\,
                                    \Delta_j u(x^{i,-x_i}).
$$
逐项展开 $P_j$ 就得此式，$j=i$ 的贡献是 $-\Delta_i u$。故
$$
  (\partial_s-K)W(u)
  \le -2W(u)-\nu\sum_{i\ne j}|\Delta_i\Delta_j u|^2+
        2\sum_{i\ne j}a_{ji}|\Delta_i u|
                            (|\Delta_j u|+|\Delta_i\Delta_j u|).
$$
用 Young 不等式和行列和小量，右端至多 $-c W(u)$，得到首式。对 $0\le v\le s$，$P_v^K(P_{s-v}^K f)^2$ 的导数至少为 $\nu P_v^K W(P_{s-v}^K f)$，由首式至少为 $\nu e^{cv} W(P_s^K f)$。积分即得后式。特别 $r$ 在 $(0,\infty)$ 可积。

## 正密度的相对衰减

写 $h_s=e^{sL}h$，它仍递增。设
$$
       R_s=\max_{i,x}\left(\frac{h_s(x^{i,+})}{h_s(x^{i,-})}-1\right).
$$
则对固定 $c,C>0$ 有
$$
   R_s\le C N^{-1/2} e^{-cs},\qquad
     e^{vL}h_s^2(x)\le C h_{s+v}(x)^2\quad(s,v\ge0).               \tag{3}
$$
在取最大的一对配置比较两份生成元。更新 $i$ 时，分子减 $(1+R_s)$ 倍分母的导数贡献最多 $-R_s h_s(x^{i,-})$。更新 $j\ne i$ 时，给定 $j$ 的两个值各有同一个比值上盖，只需支付两份 $p_j$ 的差。因此 $R_s$ 的上右导数至多
$$
                    -R_s+(1+R_s)R_s\max_i\sum_j a_{ji}.
$$
由 $R_0\le e^{1/\sqrt N}-1$ 得首式。其次 $(\partial_s-L)h_s^2\ge-C e^{-2cs} h_s^2$，用 $\sum_i|\Delta_i h_s|^2\le 2N R_s^2 h_s^2$ 即可。沿半群积分得到后式。

## 双配置的外部振幅

给定 $A\ne\varnothing$，取[扩集 (1)–(2)](shield.md)的 $D$。下文将 $D$ 中两个坐标都纳入内部，余下坐标为外部。对外部相同的两表 $x,y$，由条件均值的正负夹逼、共同实场差，均有
$$
       C(D)\le C_1 C(A),\qquad
       \sum_{j\ {\rm 外部}}|p_j(x)-p_j(y)|\le C_1 B C(A).         \tag{4}
$$
$A$ 是单站时还可取 $D=A$，由二点行和即可。

定义向上跳率
$$
        b_{s,j}(x)=\mathbf1_{\{x_j=-1\}}p_j(x)
                           \frac{\Delta_j h_s(x)}{h_s(x)} .
$$
要证有非负可积函数 $a(s)$，$\int_0^\infty a(s)\,ds\le C$，使
$$
             \sum_{j\ {\rm 外部}}
                    |b_{s,j}(x)-b_{s,j}(y)|\le a(s) C(A) .          \tag{5}
$$
若 $C(A)\ge\sqrt N$，所有坐标的率直接用 (3) 求和即得。以下 $M=C(A)<\sqrt N$。

构造一张只用于估计的扩充表，含两套内部坐标和一套共同外部坐标。记为 $(x_D,y_D,u)$，$x=(x_D,u),y=(y_D,u)$。用 $K$ 表如下更新。两套内部坐标分别用 $x,y$ 的原条件率，外部只按 $x$ 的原条件率更新。仍有一致有限能量，行列和至多加倍，故 (2) 适用。第一份 $x$ 恰按原热浴演化，第二份不作此要求。置
$$
 U_s=h_s(x)-h_s(y),\qquad
          (\partial_s-K)U_s
              =\sum_{j\ {\rm 外部}}
                     (p_j(x)-p_j(y))\,\Delta_j h_s(y)=F_s .
$$
由 (3)–(4)，
$$
       |U_0|\le C(M/\sqrt N)h(x),\qquad
       |F_s|\le C B(M/\sqrt N)e^{-cs}h_s(y).
$$
用 $P_v^K h_s(x)=h_{s+v}(x)$，对 $U_s$ 作 Duhamel 展开，取全部扩充表上 $|U_s|/h_s(x)$ 的上确界。右端出现 $h_s(y)/h_s(x)$ 时用一加该上确界。由 Gronwall 及 $M/\sqrt N\le1$ 得
$$
              |U_s|\le C(M/\sqrt N)h_s(x) .                       \tag{6}
$$
再次用同一展开，这次对每一项用 (2) 后式。由 (3)，各项作用在 $h_u(x)^2$ 上只需以常数倍 $h_s(x)^2$ 支付，故
$$
      \frac{\sqrt{W(U_s)}}{h_s(x)}
          \le C\frac M{\sqrt N}\left[r(s)
                       +\int_0^s r(s-v)e^{-cv}\,dv\right].          \tag{7}
$$
$W$ 取扩充表全部坐标，特别包含共同改变外部一站的差分。

在 (5) 左侧，改变 $p_j$ 的费用由 (4) 乘 $R_s$ 支付。对共同负号处的比值差用
$$
 \left|\frac{\Delta_j h_s(x)}{h_s(x)}
                   -\frac{\Delta_j h_s(y)}{h_s(y)}\right|
       \le \frac{|\Delta_j U_s|}{h_s(x)}
                     +R_s\frac{|U_s|}{h_s(x)} .
$$
第一项求和用 $\sqrt{2N}$ 乘 (7)，第二项用 (3)、(6) 后求和。于是 (5) 成立，$a$ 可取 $e^{-cs},r(s)$ 及其卷积之和的固定倍。对单个坐标 $i$ 改变，由单站版 (4)–(5)，再把该位置的两个率以 $2R_s$ 支付，得到
$$
        \sum_j|b_{s,j}(x)-b_{s,j}(x^{i,-x_i})|\le a(s)              \tag{8}
$$
增大可积函数的固定系数即可。

## 倒放净流

定义 $A_s f(x)=\sum_j b_{s,j}(x)[f(x^{j,+})-f(x)]$。令 $f_s$ 满足 $\partial_s f_s=A_s f_s,\ f_0=f$。则
$$
                   E_\mu[h_s f_s]=E_\mu[h f].                      \tag{9}
$$
逐条边核对。在负端 $x$ 的正向净速率乘密度为 $\mu(x)p_j(x)\Delta_j h_s(x)$。对 $e^{sL}h$，同一边使负端增加此质量、正端减少此质量，由热浴的详细平衡。故 (9) 的导数为零。

对固定 $s$，$f_s(x)$ 是从 $x$ 开始、依次用时刻由 $s$ 降到零的生成元 $A_v$ 得到的终点 $f$ 期望。有限表上由短步乘积或向初时刻的后向方程即可识别。只允许向上跳，故终点大于等于起点。按 (3) 总跳率对 $s$ 可积，固定有限表上 $f_s$ 一致收敛。$h_s$ 收敛到一，(9) 给出所需推送边际。

最后，对起点 $x,y$ 取 $A=A(x,y)$ 和 $D$ 如 (4)。两条向上路径在外部用共同速率部分同时跳，额外速率单跳，内部可以任意耦合。若已有 $m$ 个外部坐标不同，新增外部不同的速率至多
$$
                            a(v)(C(A)+m).
$$
确实，先将两份输入的外部改为相同，用 (5)，再按 (8) 逐项恢复。由 Gronwall 和 $m$ 初值为零，终点外部错配数期望至多 $C C(A)$。内部的全部错配只付 $C(D)$。由次可加，终点的期望距离至多 $C' C(A)$，取时间极限得 (1)。递减密度可翻转全部符号处理。
