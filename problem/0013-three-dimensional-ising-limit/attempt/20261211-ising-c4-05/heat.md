# 高斯窗的梯度、零偏与局部压强

**条件证明，ising-c4-05。** 用[标记比较 (1)–(6)](stein.md)及其输入。以下高斯窗在二维真面内。另用 t13t [反号根的实强度完全单调性](../20261211-conformal-locality/choice/magnetic/delete.md)。只取同一条实际切线。

## 梯度平方给出同一伸缩标记

取 $t>0$，$f_t(x)=(4\pi t)^{-1}\exp(-|x|^2/(4t))$，$U_t(a)=\xi(f_t(\cdot-a))$，省略 $a$ 时在原点取值。令
$$
 v_t(x)=2t\,\frac{e^{|x|^2/(4t)}-1}{|x|^2}\,x,\qquad
 V_t=E U_t^2,\quad \eta_t=-t\,\partial_t\log V_t .
$$
原点按连续延拓。重用[标记稿](stein.md)的 $A_t,B_t$，即取边权 $f_t(x)f_t(y)$ 乘 $|x-y|^2,w_{v_t}$。下标改为热时间，对数长度的导数是 $2t\partial_t$。对任意单位水平向量 $e$，
$$
 \boxed{\quad
 E[A_t\mid U_t]= 2t E[|\nabla U_t|^2\mid U_t]
                        =4t E[|\partial_e U_t|^2\mid U_t].
 \quad}                                                             \tag{1}
$$
因而把高斯窗的伸缩标记投到该窗自己时，等价于用真实磁迹中的一枚平移导数的平方重权。无需先求给定平面后的条件协方差。

确实 $\operatorname{div}(f_t v_t)=f_t$。$v_t(x)=x\sum_{j\ge0} (|x|^2/(4t))^j/(2(j+1)!)$，故 $Dv_t\ge I/2$，除原点外严格。它没有[标记稿 (1)](stein.md)的多项式上盖，改核对如下。$b_t=f_t v_t$ 的大小为 $O_t((1+|x|)^{-1})$，一阶导数为 $O_t((1+|x|)^{-2})$。用
$$
 f_t(x)f_t(y) w_{v_t}(x,y)=
           [b_t(x)f_t(y)-b_t(y)f_t(x)]\cdot(x-y).
$$
距离小于一时用平均值定理，右边至多 $C_t e^{-c_t|x|^2}|x-y|^2$。距离大于一时，对第一项在 $|x-y|\ge 2|y|+1$ 直接用 $C_t f_t(y)$，余下 $x$ 区用 $C_t(1+|y|)f_t(y)$。第二项交换两端。乘 $K_0=-K'(r)/r$ 后均可积。远处截断时同时截断 $b_t,f_t$，同一差式有一致上盖，截断散度的尾部同[标记稿](stein.md)。(2)、(3)、(6) 及相应严格比较因此适用，$\eta_t$ 与零和二均有统一距离。

取 $\Phi$ 为有界光滑函数的二次原函数。因 $\partial_t U_t=\Delta U_t$，平移不变性给
$$
    \partial_t E\Phi(U_t)=E[\Phi'(U_t)\Delta U_t]
                         =-E[\Phi''(U_t)|\nabla U_t|^2].
$$
窗对参数在任意有限阶矩中可微，混合项由 Wick 可积，故可微分。配[标记稿 (2)](stein.md)即得首个等号。末个等号是固定原点的二维旋转不变。还可对任意固定方向用同一论证把 $2t|\partial_eU_t|^2$ 换成权 $(e\cdot(x-y))^2 f_t(x)f_t(y)$ 的标记，在给出 $U_t$ 后二者相等。

## 两份条件比较

记 $Z=U_t/\sqrt{V_t}$。$Y=\partial_eU_t/\sqrt{E|\partial_eU_t|^2}$。零偏测度记为 $\beta$，即 $\beta(ds)=E[Z\mathbf1_{\{Z>s\}}]\,ds$。由 (1) 与[标记稿 (3)、(6)](stein.md)，
$$
 \begin{split}
       E[Y^2 \mathbf1_{\{Z\in ds\}}]&\le (2/\eta_t)\,\beta(ds),\\
       E[Y^2\psi(Z)] &\le E\psi(Z),\\
       \int\psi\,d\beta-\tfrac{\eta_t}{2}E[Y^2\psi(Z)]
                      &\le(1-\tfrac{\eta_t}{2})E\psi(Z)
                     \qquad(\psi\text{ 凸}).                        \tag{2}
 \end{split}
$$
第一行在正零偏质量的集合上严格。后二行只要求积分有定义，可先对截斜率凸函数使用。因 $E Y^2=1$，这尤其给出 $\operatorname{Cov}(Y^2,|Z|^p)\le0$ 于 $p\ge1$。对非负实 $v$，
$$
         \frac{E[Y^2 e^{\sqrt v Z}]}{E e^{\sqrt v Z}}
$$
完全单调。由 (1) 化成正边权下反号对磁二点在面倾斜下的平均，固定小高度先用[删除稿](../20261211-conformal-locality/choice/magnetic/delete.md)的有限差分符号。高度与格距极限后仍保留符号，可先用光滑截断的非负高斯源。积分的上盖为零倾斜的同一核。送截断时用 Wick 和[标记稿 (4)](stein.md)的指数可积性。零点附近分子分母解析，正实轴分母为正，故由差分得导数的说法。翻号及旋转给出倾斜下的平移导数均值为零，所以此商也就是 $Y$ 在相同倾斜下的方差。

## 微分检验

令
$$
         \mathcal P(t,q)=\log E e^{qU_t}.
$$
对任意 $q\ne0$，
$$
 \begin{aligned}
   -\frac{2t\,\partial_t\mathcal P(t,q)}{q\,\partial_q\mathcal P(t,q)}
     &=\frac{E[A_t e^{qU_t}]}{E[B_t e^{qU_t}]}\\
     &=\frac{2t\,q\,E[|\nabla U_t|^2 e^{qU_t}]}
                       {E[U_t e^{qU_t}]}\ \in (0,2).              \tag{3}
 \end{aligned}
$$
$q=0$ 的连续值为 $\eta_t$。给定 $t$，下列三项等价。
* 对所有非零实 $q$，(3) 的商都等于 $\eta_t$。
* $\mathcal L(Z)$ 经 $Y^2$ 重权后恰为 $\beta$。
* 在 $L^2$ 条件期望下有
  $$
              E[-2t\,\Delta U_t\mid U_t]=\eta_t U_t .               \tag{4}
  $$

第一、二项由指数矩唯一性与标记公式互推。对光滑有界导数函数，平移不变性给
$$
  E[-2t\,\Delta U_t\,\psi(U_t)]
                =2t E[|\nabla U_t|^2\psi'(U_t)] .
$$
以零偏分布的定义和 (1) 比较即得第三项的等价性。对偶数阶 $m\ge4$，逐个导数为
$$
           2t\,\frac d{dt} E Z^m
             =m\eta_t\big(EZ^m-(m-1) E[Y^2 Z^{m-2}]\big).          \tag{5}
$$
这一步用了 $2t\partial_t\log\sqrt{V_t}=-\eta_t$。因此在同一条切线上，若 (4) 在每个 $t$ 成立，该窗经过方差归一的边际分布不随热时间变化。这里没有把一枚高斯窗的标量分布认作全律。下面说明多窗的扩展。

## 热平滑的共同参数

取任意 $f\in C_c^\infty(\mathbb R^2)$，$U=(e^{t\Delta}\xi)(f)$。由平移不变性，对于同一 $f$ 仍有 $-\partial_t E\Phi(U)=E[|\nabla U|^2\Phi''(U)]$，梯度指移动整个 $f$ 的中心。另对 $V=\xi(v)$、$v=e^{t\Delta}f$，设
$$
 R_f(x,y)=
       [v(y)\nabla v(x)-v(x)\nabla v(y)]\cdot(y-x).
$$
则
$$
      E\left[|\nabla U|^2\mid U\right]
                  =E\left[\iint R_f(x,y)\,d\Pi(x,y)\ \middle|\ U\right].
                                                                    \tag{6}
$$
取[标记稿 (5)](stein.md)所用的向量密度为 $-\nabla v$，散度的相反数是 $\Delta v$。即使 $v$ 变号也可用，因为对称化后的等式只用 $b(x)v(y)-b(y)v(x)$。或取一个处处正且有多项式尾的光滑窗 $w$，先对 $v+\tau w$ 且 $\tau$ 充分大使用紧支截断再逐阶比较多项式系数。快速下降和二次消失足以保证两端可积。若 $v>0$ 且 $\log v$ 凹，$R_f$ 逐点非负，此时给定 $U$ 后的梯度平方标记也满足与 (2) 第二行相同的凸序上盖。任意符号下只给出条件均值的非负性。

(6) 为热时间的比较。只有高斯初始质量等特定窗有热流与放大完全相同的关系。尚缺 (3) 的精确恒定性，亦未得到跨格距配平。

