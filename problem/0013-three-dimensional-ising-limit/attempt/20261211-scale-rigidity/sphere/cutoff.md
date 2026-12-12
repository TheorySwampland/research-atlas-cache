# 对标记热核之差取正实幂

在[谱锥增益 (1)–(8)](../lacunary/cone.md)的候选输入下，改进该稿的幂次。取标记位置 $y$，标记生成元 $K$，$S_t=e^{-tK}$，$D e^{-tA}=S_t D$，$\mathbf p$ 为真面水平动量，$p=|\mathbf p|$，$P$ 是一轴分量。梯度记号和 Fourier 约定同[径向密度](../lacunary/profile.md)。对任一实际切线上的单位首态 $v$ 取
$$
      U_s=e^{(1-s)P}v,\qquad
      d\nu_s=\text{单位向量 }U_s/\|U_s\|\text{ 的 }(A,p)\text{ 联合谱律}.
$$
$E$ 表 $A$ 的谱变量，首谱为 $\lambda$。只使用 $E\ge p$，**不**假设整个标记空间上 $K\ge p$。

## 结论

固定 $0<\delta<\min(1,2p_*-2)$，其中 $p_*>1$ 为 t16v [标记传播 (1)][prop]的壁臂指数。取实数 $q>0$，要求 $q+1/2-\lambda\ge c_0>0$。在此范围内，对固定 $q,c_0,\delta$ 有
$$
 \boxed{\begin{aligned}
     \int_{p\ge p_0}(1+sp)\frac Ep(1-e^{-s(E-p)})^q d\nu_s
            &\le C\,\eta_q(s),\\
      s\int(E-p)d\nu_s
            &\le C\,\eta_q(s)^{1/\max(1,q)},\\
   \eta_q(s)&=s^{(\delta/2)\min(1,q)}
               (1+\mathbf1_{q=1}|\log s|).
 \end{aligned}}                                                     \tag{1}
$$
$p_0$ 可取共同大常数。特别在 $\lambda\le 3/2-\epsilon_0$ 的族上，取 $q<1$ 充分接近一，第二行可取任一严格小于 $\min(1/2,p_*-1)$ 的正幂。没有给出 $O(s)$。

## 标记空间的有界差

固定 $t\asymp s$，令
$$
        T=e^{-t p}-S_t,\qquad
        T_{\rm phys}=e^{-tp}-e^{-tA}.
$$
第一式在标记空间，第二式在物理空间。$T$ 自伴，谱在 $[-1,1]$ 内，$T_{\rm phys}\ge0$。二者通过 $D$ 交织。由[谱锥增益 (3)](../lacunary/cone.md)及 $e^{-tp}$ 的水平 Lipschitz 上盖，
$$
      \|[y,T]F\|\le C s^\delta\|F\|^\delta
                         (s\|F\|+\|y F\|)^{1-\delta} .              \tag{2}
$$
$F$ 在位置一次图中。该图中 $T$ 有界，故 $e^{iuT}$ 可按幂级数作用。用实参数幺正性消去齐次项，记 $m=s\|F\|+\|y F\|$，则
$$
 \begin{aligned}
    s\|F\|+\|y e^{iuT}F\|
          &\le [m^\delta+C|u|s^\delta\|F\|^\delta]^{1/\delta},\\
      \|[y,e^{iuT}]F\|
          &\le C |u|s^\delta\|F\|^\delta
             [m^\delta+C|u|s^\delta\|F\|^\delta]^{1/\delta-1}.
 \end{aligned}                                                      \tag{3}
$$
第一行由 $e^{-iuT}y e^{iuT}F$ 的导数范数用 (2) 积分，第二行用同一导数与第一行。

先归一 $\|U_s\|=1$，令 $F=D U_s$。由虚移本征式实部，$\sqrt s\|F\|+\|y F\|\le C$。记 $\epsilon=s^{\delta/2}$。取非减光滑 $0\le\chi\le1$，在 $(-\infty,1]$ 为零、在 $[2,\infty)$ 为一，置
$$
             H(x)=x_+^q\chi(x/\epsilon),\qquad -1\le x\le1 .
$$
则
$$
                   \|[y,H(T)]F\|\le C\eta_q(s).                    \tag{4}
$$
将 $H$ 在谱外光滑截断，按 $x\asymp l$ 分到二幂带 $\epsilon/2\le l\le 2$。每份是 $l^q h_l(x/l)$，$h_l$ 共同紧支且各阶导数一致有界。用 Fourier 反演和 (3)，对 $u=\xi/l$ 的交换子费用至多 $C(\epsilon/l)|\xi|(1+|\xi|)^{1/\delta-1}$。故各带为 $C\epsilon l^{q-1}$，求和即得。此处只需对完整非负乘子 $H$ 取交换子，避免了对平方根另付的损失。

## 只抽出角向平方

记 $\theta=1-s$，$G=H(T_{\rm phys})U_s$，则 $D G=H(T)F$，由 (4) 属于位置一次图。对水平 Fourier 极坐标 $(p,\varphi)$，定义作用在标记 Fourier 向量上的两个一阶算子
$$
        B_r=\partial_p,\qquad
        B_\varphi=p^{-1}\partial_\varphi+\theta\sin\varphi .
$$
有精确等式，$Q=D^*|y|^2 D$，
$$
   \Re Q(G,U_s)=
      \sum_{i=r,\varphi}\Re\langle B_i\widehat{D G},B_i\widehat F\rangle
       +\theta^2\int E H(e^{-tp}-e^{-tE})
               \frac{\mu(2\theta p)}{2\theta p}\,d\nu_s ,
                                                                    \tag{5}
$$
其中 $\mu=I_0'/I_0$，在零点连续延拓 $\mu(x)/x$。确实 $U_s,G$ 都是径向向量乘 $e^{\theta p\cos\varphi}$。剥下虚移后两槽在每一半径的纤维内积与角度无关，故两份角导数交叉项之和为零。虚移指数自己贡献 $\theta^2\sin^2\varphi$，在角积分分部，用
$\int\sin^2\varphi\, e^{x\cos\varphi}d\varphi=\int\cos\varphi\,e^{x\cos\varphi}d\varphi/x$。能量权 $E$ 来自 $D^*D=A$。可先在任意正紧半径带内计算再取极限。特别 $G=U_s$ 的相同计算给
$$
                \sum_{i=r,\varphi}\|B_i\widehat F\|^2
                        \le Q[U_s]\le\lambda,\qquad
                \int\frac E{1+p}\,d\nu_s\le C ,
$$
末项用 $\mu(x)/x\asymp(1+x)^{-1}$。由 (4) 和 $H(T)\ge0$，(5) 中的第一项至少为 $-C\eta_q(s)$。理由是 $B_i$ 的微分部分只是两个普通 Fourier 导数的有界系数组合，其余标量位置乘子在动量表象中与 $T$ 对易。这里不需要 $K$ 在动量上的逐纤维可微性。

## 正系数

用 $G$ 测 $[(1-\theta^2)A+Q+2i\theta J-\lambda]U_s=0$。推进项按[谱锥稿 (7)](../lacunary/cone.md)的截断证明取实部。若 $a_*=e^{-tp}-e^{-tE}$，则
$$
     \Re\, 2i\theta\langle G,J U_s\rangle
       =\int\theta\mu(2\theta p)t(E e^{-tp}-p e^{-tE})H'(a_*)\,d\nu_s .
$$
按同一共同图逼近，微分只沿真实推进，算式先在水平截断上取。$H'$ 对固定 $s$ 有界，$E$ 项在 $\nu_s$ 可积，撤截断也可直接在一阶位置型中进行。具体地截断 $U$ 后 $U$ 属于推进域且有 $A$ 算子图，后者由 $v\in\operatorname{Dom} A$。沿推进的谱乘子差商由常数倍 $A$ 支配，故交换式可用。$G$ 和 $U_s$ 在 $Q$ 型域，去截断时波和 $G$ 都按同一水平乘子强收敛。

$a_* H'(a_*)\ge q H(a_*)$ 且
$$
       \frac{t(Ee^{-tp}-p e^{-tE})}{a_*}
            =tE+\frac{z}{e^z-1}\ge1+tp,\qquad z=t(E-p).
$$
在 $a_*=0$ 用零乘子。结合 (5)，得到
$$
    \int H(a_*)\left[
        (1-\theta^2)E+\frac{\theta\mu(2\theta p)}2\frac Ep
               +q\theta\mu(2\theta p)(1+tp)-\lambda
                   \right]d\nu_s\le C\eta_q(s).
$$
由 $q+1/2-\lambda\ge c_0$，在充分大 $p\ge p_0$、充分小 $s$ 上，中括号至少为 $c(1+sp)E/p$。在 $p<p_0$ 上仅需付 $\lambda H(a_*)\le C (sE)^{\min(1,q)}$，用上面的低段能量上盖。去掉 $\chi$ 的代价至多
$$
            C\epsilon^q\int_{p\ge p_0}(1+sp)(E/p)d\nu_s
                               \le C'\epsilon^q .
$$
由此得到 (1) 第一行在乘子替为 $e^{-qtp}(1-e^{-t(E-p)})^q$ 时的版本。

最后在该版本取虚移余距 $s/2$、$t=s/(2q)$。按[临界枝 (2)](branch.md)，两份归一平方范数可比。角平均比
$I_0(2(1-s)p)/I_0(2(1-s/2)p)\le C e^{-sp}$，足够支付 $e^{-qtp}$。又 $1-e^{-t(E-p)}$ 与 $1-e^{-s(E-p)}$ 可比，证 (1) 首行。在 $s(E-p)\ge1$ 上该行控制带一次能量的费用，其余部分用 Hölder 或 $q\le1$，另加低动量 $O(s)$，得第二行。

[prop]: ../../20261211-tangent-uniqueness/harnack/rotation/propagation.md
