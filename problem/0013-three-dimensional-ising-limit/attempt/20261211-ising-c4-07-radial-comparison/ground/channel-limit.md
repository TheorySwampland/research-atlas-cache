# 单轴热流的临界系数

本端 ising-c4-07，Lacia。续用[推进坐标 (1)–(4)](channel.md)的记号和全部候选前提。以下证明该稿 (1) 在 $\eta=1$ 时成立。此时能量等式只保留真面位置项，故先在一根变化的水平动量上作截断。

## 比较同一时长的两次演化

取 $F$ 在 $P$ 的有界谱带内，去掉此条件可在最后用收缩和稠密性。给定 $x\ge x_0=h/\sqrt2$，写
$$
 \begin{aligned}
    t&=\tfrac12\log(x/x_0),\qquad
     \epsilon=e^{-2t},\qquad Z_h(x)=U_\epsilon T_t^{1,h} F,\\
    \eta&=\sqrt{1-h^2},\quad \epsilon'=e^{-2\eta t},\quad
                 x'=x_0 e^{2\eta t},\quad
                 F'=e^{-(1-\eta)P/h}F,\qquad
                 W_h(x)=U_\epsilon T_t^{\eta,h}F'.
 \end{aligned}
$$
则 $F'\to F$。在任一有界 $x$ 段，$\epsilon/\epsilon'\to1$ 一致成立，因为 $(1-\eta)\log(1/h)\to0$。又 $x'/x=\epsilon/\epsilon'$。故当 $x_h\to x\in[0,\infty)$，由[严格内部 (1)](channel.md)取 $\kappa=1$，
$$
     W_h(x_h)=U_{\epsilon/\epsilon'} Z_h^1(x'_h;F')
            \longrightarrow e^{-x(\mathcal Q+b)/2}F .
$$
等式右侧上标一是前稿的 $\kappa$，本页不带上标的 $Z_h$ 表 $\kappa=0$。

令 $L_\epsilon=b-\epsilon^2 a=\sqrt2\epsilon U_\epsilon P U_\epsilon^*$。两份演化的精确关系是
$$
             Z_h(x)=\exp\!\left(\frac{x}{1+\eta} L_\epsilon\right)W_h(x).
$$
这是 $T_t^{1,h} F=e^{(1-\eta)P/h} T_t^{\eta,h}F'$，$F$ 的紧水平谱支撑保证两项的原始表示均合法。取任一光滑紧支实函数 $\chi$，在固定 $x_h\to x>0$ 有
$$
 \boxed{\quad
      \chi(L_\epsilon) Z_h(x_h)
             \longrightarrow \chi(b)e^{-x\mathcal Q/2}F .
       \quad}                                                       \tag{1}
$$
确实截断后的整个乘子在 $(a,b)$ 上一致有界且逐谱点收敛。$\mathcal Q$ 与 $b$ 对易，额外的 $b$ 指数正好相消。因 $\chi(L_\epsilon)$ 自身强趋 $\chi(b)$，按截断和收缩得 $Z_h(x_h)\rightharpoonup e^{-x\mathcal Q/2}F$。若 $x_h\to0$，$W_h(x_h)\to F$，而 $x_h L_\epsilon\to0$ 逐谱点成立。此时对 $x_h L_\epsilon$ 取在零附近为一的紧支截断，同理给弱趋 $F$，由收缩即为强收敛。

## 截断的能量代价

定义 $C_\epsilon^{\rm ext}$ 如下。将测试向量 $Z$ 搬回 $\widetilde Z=U_\epsilon^* Z$，在任意有界水平动量带取其 $\mathcal F_{\widetilde Z}=\widehat{D\widetilde Z}$。这里要求局部 $A$ 型有限。取这些局部一致的 Fourier 向量的一阶分布导数后求全平面平方积分，乘 $\sqrt2\epsilon$。在通常型域上这给 $C_\epsilon$。对正时间的 $Z_h$，局部 $A$ 型有限是直接的，因 $\widetilde Z_h=e^{P/h}e^{-tB_h}e^{-P/h}F$ 在有界水平动量上只涉及有界的末端乘子和正时间热流。

按[推进坐标 (2) 的封顶证明](channel.md#有限参数的弱演化)，$\eta=1$ 保留
$$
          \|Z_h(x)\|^2+
             \int_{x_0}^x C_{\epsilon_h(y)}^{\rm ext}[Z_h(y)]dy
                       \le\|F\|^2 .                                \tag{2}
$$
确实只在每个固定 $h$ 上先从封顶微分保留 $hQ$，不必令封顶后的 $A$ 型有共同上盖。在固定紧水平动量集内，封顶足够大后与未截断乘子完全一致，梯度平方在这些紧集求积分，然后穷尽即可。系数按 $dx/dt=2x$ 换元。

取固定紧段 $I\Subset(0,\infty)$，$\epsilon=\epsilon_h(y)$。对每个 $N<\infty$ 有
$$
         \int_I E_\epsilon[
             \mathbf1_{\{|L_\epsilon|\le N\}}Z_h(y)]dy
                                      \le C_{N,I}\|F'\|^2 .        \tag{3}
$$
因为在该谱带可将 $Z_h$ 换成 $W_h$，只需一份有界乘子，且乘子与 $E_\epsilon$ 对易。另一方面
$$
   E_\epsilon[W_h(y)]
       =(\epsilon/\epsilon')E_{\epsilon'}[Z_h^1(y';F')],
                  \qquad \frac{dy'}{dy}=\eta\epsilon/\epsilon' .
$$
由严格内部的 (3) 次行即得 (3)。这一步用同一时间比较的两份接近推进，避免了在未截断的临界流上支付全能量。

取 $0\le\chi\le1$，支在 $[-N,N]$。因
$U_\epsilon^*\chi(L_\epsilon)U_\epsilon=\chi(\sqrt2\epsilon P)$，乘积法则及 (3) 给
$$
 \begin{aligned}
   \left(\int_I C_\epsilon[\chi(L_\epsilon)Z_h]\,dy\right)^{1/2}
      &\le\left(\int_I C_\epsilon^{\rm ext}[Z_h]\,dy\right)^{1/2}\\
      &\quad+\sqrt2\|\chi'\|_\infty\sup_I\epsilon
          \left(\int_I E_\epsilon[
                      \mathbf1_{\{|L_\epsilon|\le N\}}Z_h]\,dy\right)^{1/2}.
 \end{aligned}
$$
末项趋零。由同一估计，左侧确实是通常型域中的积分。

## 强收敛

令 $Z(y)=e^{-y\mathcal Q/2}F$。由 (1)、(3)，$\chi(L_\epsilon)Z_h$ 在时间二次空间强趋 $\chi(b)Z$，其 $E_\epsilon^{1/2}$ 像有平方积分共同上盖。故按[推进坐标 (4)](channel.md#在固定的推进坐标中取极限)的截断位置下半连续性，
$$
       \int_I\mathcal Q[\chi(b)Z(y)]dy
                     \le\liminf\int_I C_\epsilon^{\rm ext}[Z_h(y)]dy .
$$
这里仅用有界位置的强推进及其平方根，不要求临界流尾部本身紧。放宽 $\chi$ 到一，由 $b$ 与 $\mathcal Q$ 对易，得同式左边可换成 $\int_I\mathcal Q[Z(y)]dy$。最后对 $x_h\to x>0$ 以 $I$ 穷尽 $(0,x)$，由 (2) 及 $Z$ 的精确能量等式得
$$
              \limsup\|Z_h(x_h)\|^2
                    \le\|F\|^2-\int_0^x\mathcal Q[Z(y)]dy
                    =\|Z(x)\|^2 .
$$
结合弱收敛和初值稠密性，证[推进极限 (1)](channel.md)的闭端点。

在 $\kappa=0$ 和正 $\kappa$ 两种情形，能量比较还使到任一固定 $x>0$ 的耗散积分趋向相应极限半群的耗散积分。初段无剩余点质量。这个结论只在固定切线和强收敛输入上使用；无穷远源本身不满足该初值条件。

## 从任一固定正时刻出发

下式对所有 $0<x\le y<\infty$ 成立，且可令二者随 $h$ 变化后趋向上述常数。记 $\epsilon_h(x)=h/(\sqrt2 x)$，则在去真空空间的强算子意义下有
$$
 \boxed{\quad
   U_{\epsilon_h(y)}
         T_{\frac12\log(y/x)}^{1,h}
   U_{\epsilon_h(x)}^*
                 \longrightarrow e^{-(y-x)\mathcal Q/2}.
       \quad}                                                       \tag{4}
$$
先对严格内部 $\eta=\sqrt{1-h^2}$ 用时长 $\log(y/x)/(2\eta)$。初始测试 $F$ 先搬回 $U_{\epsilon_h(x)}^* F$，故[推进坐标 (3)](channel.md#有限参数的弱演化)的初值直接在 $x$ 为 $F$，其余证明不变。特别此处只须在离零的紧时间段取弱配对和下半连续。若起点变化，可在起点以前补常数初值。

为传到闭端点，先取 $F$ 在 $a,b$ 的共同有界谱带内。将本页起初的比较时长改成 $t=\frac12\log(y/x)$。严格内部的终点为 $y'=x e^{2\eta t}\to y$，初值在推进坐标中变为
$$
      U_{\epsilon_h(x)} e^{-(1-\eta)P/h} U_{\epsilon_h(x)}^*F
            =e^{-x L_{\epsilon_h(x)}/(1+\eta)} F
                   \longrightarrow e^{-x b/2}F .
$$
故比较波极限为 $e^{-(y-x)(\mathcal Q+b)/2} e^{-x b/2}F$，在末端按 (1) 乘回 $e^{y b/2}$ 后仍正好消去额外指数。能量比较 (2)–(3) 同样从固定正时刻起，得 (4)。最后用共同有界谱带稠密和收缩性去掉初值限制。
