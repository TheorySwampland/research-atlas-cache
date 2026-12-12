# 逐点变分的首端平段有统一长度

ising-max-04（t180），Lacia。候选。用[正次幂矩 (4)–(6)](moment.md)、[水平切线 (1)–(3)](flat.md)（56995737）、[逐点能量 (1)](potential.md)（e99ec541）。同一实际切线内的定量式。这里的平段是逐位置变分值的，和跨场的截顶最佳比 $M(c)$ 平段是不同对象。

## 两个端点上盖

取 $\eta$ 为正次幂矩 (4) 的指数，必要时减小到 $0<\eta<1/3$。置
$$
          \theta=\frac{\eta}{1-\eta},\qquad
          p=\frac{\theta}{1-\theta}>0 .
$$
$\mu$ 是任意有界紧支概率体密度，$X$ 为任意实际切线的正倍数。略去下标，记 $E(x)=\mathcal E_X(\mu,x)$，$B=E(0)$。则
$$
 \boxed{\begin{aligned}
         0\le B-E(x)&\le C x^{1+p} B\qquad(0\le x\le1),\\
         E(x)&=B\qquad
               (0\le x\le c(g_R/B)^{1/p},\
                                \operatorname{supp}\mu\subset Q_R).
 \end{aligned}}                                                     \tag{1}
$$
$B\gtrsim g_R$ 用[逐点能量 (1)](potential.md)，所以第二行区间可取在 $[0,1/2]$ 内。有限标签版本若不准细分，不能从这里套用。

确实若 $E(x)<B$ 且 $x$ 小，取[水平切线 (2)](flat.md)的表 $u$，记
$$
     q=J(u),\quad A=\int h_y(u)\,du(y),\quad
                    P=\int\sqrt{h_y(u)}\,du(y).
$$
此时 $x=q^2/P^2$、$E=(A-q)/P^2$，并有 $B-E\le x/q$。设 $t=q/A\le x$。正次幂矩 (5) 给
$$
             t/x\le C t^\theta,\qquad t\le C x^{1+p}.
$$
所以 $(B-E)/B\le (x/q)/E=t/(1-t)$，得首行，较大的 $x$ 直接付常数。若 $g_R q\le1$，还有 $B\ge E=(1-t)x/(t q)\gtrsim g_R x^{-p}$。若 $g_R q\ge1$，记 $z=g_R q^2/A$。由正次幂矩 (6) 得 $z/x\le C z^\theta$，故 $z\le C x^{1+p}$，再次有 $E=g_R(1-t)x/z\gtrsim g_R x^{-p}$。反过来即得平段。

## 近端的两种法向

记 $F(f)\le1$，$f$ 为非负非零有界紧支体窗，$\alpha$ 为绝对连续于 $f$ 的概率。只要对某 $0<\lambda\le1$ 有
$$
    \int_{\{f>0\}}\frac{d\alpha}{w}\ge\lambda
            \qquad(F(wf)\le1,\ w>0\text{ 有界可测}),             \tag{2}
$$
令 $m=(\int\sqrt{df\,d\alpha})^2$，则在 $J(f)<\infty$ 时
$$
 \boxed{\qquad
       m\le C(1-\lambda)^\theta J(f),\qquad
       (g_R m)^{1/p}\,m
                     \le C(1-\lambda)J(f)
                    \quad(\operatorname{supp} f\subset Q_R).
 \qquad}                                                          \tag{3}
$$
下列两类都适用。

* 若 $\lambda\int w\,d\alpha\le F(wf)$ 于所有非负有界 $w$，则由 Cauchy 即得 (2)。
* $\alpha$ 是任意正排名的标签法向 $D_{f\mathbf1_E}\log\lambda_j(f)$，取 $\lambda=\lambda_j(f)$。也允许凸组合，$\lambda$ 取同一平均。按[倒剂量 (2)](inverse.md)（a57d5372），先取简单 $w$，再作一致逼近。原来按每份正剂量读导数的非负性沿用该稿输入。

对实际排名的法向，固定行密度 $d\alpha/df$ 有界。由单根隐函数的公式，其分子只含固定一标的正弦读数，后者可用该站翻转耦合的一次 Lipschitz 界与固定窗二点积分上盖，分母是固定非零根导数。更一般的 (2) 可先加入正下界 $w\ge a$ 并截顶 $d\alpha/df$；以下给不需交换下确界的处理。

先设密度有界，令 $\mu=\sqrt{df\,d\alpha}/\sqrt m$。任意 $u=\mu/d$（$d$ 为倒剂量）严格可行，则 $w=du/df$ 有上盖。即使有零值，可用 $w+\epsilon$，由严格可行性送零。故 $\int d\,d\mu=m^{-1}\int w^{-1}d\alpha\ge\lambda/m$。再用 $f$ 作试验，见[水平切线 (3)](flat.md)，得
$$
             \lambda/m\le B\le1/m,\qquad
                        E(x)\le1/m-x/J(f).
$$
取 $x=(1-\lambda)^{1/(1+p)}$ 用 (1) 首行；取 $x=c(g_R m)^{1/p}$ 用次行。这就给 (3)，$\lambda=1$ 时可先退一点。若密度无上盖，截到集合 $D_K=\{d\alpha/df\le K\}$，归一限制概率。对满足 $F(wf|_{D_K})\le1$ 的 $w$，用 $w$ 在 $D_K$ 上取原值，补集取一，再将全部剂量除以二只能得到固定因子的下盖。为保持精度，改取补集常数 $a_K=\sqrt{\alpha(D_K^c)}$，统一除以 $1+a_K$，由 $F(f)\le1$ 及次可加性可行。于是限制后的 (2) 可取 $\lambda_K=[\lambda/(1+a_K)-a_K]/\alpha(D_K)$，截在一，趋于 $\lambda$。原表也限制在 $D_K$，其磁荷不增，送 $K\to\infty$ 即可。

## 正首根留数

若 $F(f)=1$，取首根法向 $\alpha$，令
$\rho=\lim_{t\uparrow1}(1-t)J(tf)$。则
$$
              \boxed{\qquad
              c\,m(g_R m)^{1/p}\le \rho\le m
                       \qquad(\operatorname{supp} f\subset Q_R).
              \qquad}                                             \tag{4}
$$
下盖用 (3) 于 $tf$，$\lambda=t$、亲和量为 $tm$，再取极限。上盖由[变分 (2)](energy.md)证明中的 $P\ge q$，沿 $tf$ 逼近。具体地 $(1-t)^2 h_y(tf)\to\rho D_yF(f)$ 于固定窗积分意义，因为 $1/J$ 在首根附近光滑，点标项同固定读数传递且有该行支配，得到 $(1-t)P(tf)\to\sqrt{\rho m}$。故 $\rho\le\sqrt{\rho m}$。也可用任意有限标签的平段 (4)，先得相应有限划分上盖，再细分取极限。

## 跨场读法

设 $F_Z\le F_W$，有对同一窗的近端排名 $\lambda_{j,Z}(f)\ge1-\delta$ 和 $F_W(f)\le1$。若 $g_Z(R)J_Z(f)\le B_0$，支撑在 $Q_R$，则 $g_Z(R)m\le C B_0\delta^\theta$。09 [共同窗 (4)](../../20261211-ising-c4-09/projection/common.md) 的固定截顶平台、无等比极小对量词使此假设对所有盒内窗成立。若没有平台但适用 01 总质量谱端的量词，仍可按[局部化 (3)–(4)](affinity.md)使用；局部化本身只有渐近误差，未给跨场的一致收敛速度。
