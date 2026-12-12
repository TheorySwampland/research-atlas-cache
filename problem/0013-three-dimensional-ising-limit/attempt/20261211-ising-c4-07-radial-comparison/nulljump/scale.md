# 保留动量所在的尺度窗

Lacia，ising-c4-07。采用[逐切线奇偏振稿](fiber.md)的全部候选前提、特定三维最近邻临界 Ising 模型和单位约定。另按[两行稿](row.md)使用混合二重对易和 $J J_w=2iM J_t$。以下三页在**每一条**实际切线上给移动窗的三次下盖，最终可在无穷总剪切的测度上积分。第二页为[切线两行](transport.md)，第三页为[非齐次的循环消去](weighted.md)。此处不假定切线有尺度律。

## 读数

记 $X_t=\sigma_t X$，$B_X(1),U_p,E_X(1)$ 同[逐切线稿 (1)](fiber.md#量词与结论)，$e_X(1)=\|\Pi_w U_1\|^2$ 同[普通范数稿](local.md)。特别 $0\le e_X(1)\le E_X(1)\le2B_X(1)\le C$。给定 $0<a<1$，固定
$$
       \omega(t)=\frac{a}{\pi_{\rm c}\cosh(at)},\qquad \beta=a/2 .
$$
用整条轨道的有限权 $\omega(t)dt$ 作直积分。为了保留局部尺度，置
$$
  \begin{pmatrix} b(p)\\ j(p)^2\\ \eta(p)^2\end{pmatrix}
       =\int_{\mathbb R}\omega(t+\log p)
            \begin{pmatrix}B_{X_t}(1)\\ E_{X_t}(1)\\ e_{X_t}(1)\end{pmatrix}dt ,
             \qquad p>0 .
       \tag{1}
$$
两种量 $j,\eta$ 取非负根，分别是奇行加质量图权、不加权的幅度。$b$ 是位置泄漏的平均。下文常数允许依赖 $a$。有
$$
   j(p)\le \max(p/q,q/p)^\beta j(q),\qquad
   \eta(p)\le \max(p/q,q/p)^\beta \eta(q),\qquad
   b(p)\le \max(p/q,q/p)^a b(q).
       \tag{2}
$$
三页的目标是当 $0<z<z_0$ 时有
$$
   \boxed{\quad b(1)\le C\big[z+j(1)+\eta(z)/\sqrt z\big],
                      \qquad j(1)^2\le C \eta(1).\quad}
                                                                    \tag{3}
$$

## 正弦波与 Stieltjes 量

令 $\sigma=\sqrt{\pi_{\rm c}/2}$，$W=J_w\mathcal S,\ T=J_t\mathcal C$，$w_p=\sigma W e_p$，其中 $e_p(r)=e^{-pr}$。质量为 $M$，$D_p=(p^2+M^2)^{1/2}$。由[逐切线式 (3)–(5)](fiber.md#两层平滑)的同一换元和正弦谱支撑，
$$
 \begin{aligned}
   &\|w_p\|\le C p^{-1/2},\qquad
         \|\kappa w_p\|\le C p^{-5/2},\\
   &\Delta_p=\kappa w_p-w_p''=2p^{-3}\Pi_w U_p,\qquad
   \|\Delta_p\|=2p^{-5/2}\eta(p),\quad
   \|D_p\Delta_p\|=2p^{-3/2}j(p).
 \end{aligned}                                                       \tag{4}
$$
$\kappa=\Lambda^2$，撇号指 $p$ 导数。本页的 $\Delta_p$ 比[两行稿 (4)](row.md#奇行近似与转动)多乘 $\sigma$。剪切谱记为 $dD(m)$，由单位长度轨道窗的有界密度对 $\omega$ 加总，$dD\le Cdm$。常量参照改成随 $l>0$ 缓变的
$$
       A(p)=p^2\int_0^\infty\frac{dD(m)}{m^2+p^2},\qquad
              D(l)=2A'(l)/\pi_{\rm c}.
$$
则对每个整数 $n\ge2$ 有
$$
   \boxed{\quad
        |A(p)-p A'(p)|\le C p\,\eta(p),\qquad
                |A^{(n)}(p)|\le C_n p^{1-n} \eta(p).
        \quad}                                                       \tag{5}
$$
$0\le D(l)\le C$。以下证明及后两页中涉及单次配对的**线性**估计也对有号权 $\omega^{(k)}(t)dt$ 成立，读数的上盖始终用原正权 (1)，常数可依赖 $k$。这是因为 $|\omega^{(k)}|\le C_{a,k}\omega$，且乘中心权与所用内部算子强对易。对有号权，$A,D$ 也相应按线性定义。

## 用割线消去非恒定密度

写 $s=x+z,\ r=x-z$。积分可分解的内积允许换有号权。令
$$
           L(x,z)=\langle w_x,w_z\rangle
                        =\frac{A(x)-A(z)}{x^2-z^2}.
$$
由 (4)，
$$
   |4\partial_s\partial_r L|
       =|\partial_x^2 L-\partial_z^2 L|
      \le C\left(x^{-5/2}z^{-1/2}\eta(x)
                       +z^{-5/2}x^{-1/2}\eta(z)\right).
$$
这只用 $\kappa$ 强对易中心而且自伴。取 $x,z$ 在一个固定正紧段，在 $[s,\infty)\times[0,r]$ 定向积分，$s\to\infty$ 时 $L$ 趋零。远端被 $C s^{-3+\beta}\eta(1)$ 支配，故
$$
     |L(x,z)-L(s/2,s/2)|\le C \eta(1),\qquad
     A(x)-A(z)-(x-z)A'(s/2)=O(\eta(1)).
$$
对末式取 $\partial_x\partial_z$，在分布中得 $(x-z)A'''(s/2)=O(\eta(1))$。取一份 $r$ 小段上的非零一阶矩窗，即得 $A'''=O(\eta(1))$ 于任意固定正内段的分布，测试代价至多二阶。这个步骤也对任一有号导数权成立。

对 $A_k$ 用 $\omega^{(k)}$ 定义。质量换元给
$$
     A_k(lp)=l\int\omega^{(k)}(t+\log l) A_{X_t}(p)dt,\qquad
               (p\partial_p+2)A_k'''=A_{k+1}''' .
$$
因此对 $A_0'''$ 的所有固定阶导数，都有同阶的负二阶分布估计。乘光滑内截断后作 Fourier 变换，频率 $\xi$ 的粗上盖是 $C \eta(1)(1+|\xi|)^2$，再用任意阶导数于同一截断函数乘积即得其迅降版。Fourier 反演给 $n\ge3$ 的通常逐点估计。搬回 $p$ 处用 $\omega(\cdot+\log p)$ 作同一证明，得 (5) 的相应尺度。

由定义 $|A''(p)|\le C/p$，故可从无穷远积分 $A'''$。用 (2) 和 $\beta<1$ 得 $|A''(p)|\le C \eta(p)/p$。再从零积分 $-p A''(p)$，因 $A(p)=O(p)$、$A'(p)=O(1)$，得 (5) 首式。

## 余质量测度的可用估计

在尺度一暂置 $D_0=D(1)$，$d\Theta=dD-D_0 dm$。由 (5) 得
$$
   \left|(p\partial_p)^n\int\frac{d\Theta(m)}{m^2+p^2}\right|
                   \le C_n p^{-1}\max(p,p^{-1})^\beta \eta(1),
                     \qquad n\ge0 .
                                                                      \tag{6}
$$
例如 $A'(p)-A'(1)$ 用 $A''$ 从一积分及 (2) 即得。故固定紧正段内任意有限个分母 $m^2+p_i^2$ 的有理式，包括重合分母，只要分子为 $m^2$ 的多项式且在大端至少衰减 $m^{-2}$，对 $d\Theta$ 积分的上盖为 $C \eta(1)$ 乘系数和。可将 $m^2$ 写成 $m^2+p_i^2-p_i^2$ 逐次降次，余下的分母乘积用参数单纯形平均合为单一分母的幂，由 (6) 即可。允许同时固定阶动量导数。若再多乘单个
$$
                   m^2/(m^2+q^2),\qquad 0<q<1,
$$
也有同一上盖。只需考虑 $q$ 小于原参数最小值的一半，把新因子写成 $1-q^2/(m^2+q^2)$，后项对合并后的分母作部分分式，$q^2$ 支付了 $q^{-1-\beta}$。原式合并后若另含多项式分子的情形按前述降次。这里未得总变差上盖。

## 普通量给图量

在 $p=1$ 记 $w=w_1,\ \Delta=\Delta_1,\ H=1+M^2$。由[分离能量稿的两端二次权](gap.md#不用齐次性的混合配对)，取奇行，得到
$$
      \|H^{1/2}\kappa w\|^2=4\langle \kappa w,w\rangle .
$$
亦可直接对调和近似用 $\kappa$ 的二重对易子，因源乘 $\kappa^2$ 在短长度的代价趋零，奇偶分别成立。$Hw''=-2w-4w'$ 由质量分式成立。故
$$
        \|H^{1/2}\Delta\|^2
            =4\langle w'',w\rangle-\langle w'',H w''\rangle
                 +\Re\langle\Delta,4w-2H w''\rangle .                \tag{7}
$$
前两项在常密度 $D_0$ 时相消，由参考正弦表示 $w=\sigma e^{-r}$ 时 $\kappa w=w''$ 或一维积分分部。两项均为 (6) 允许的有理质量式，余项用 (4)。得到 (3) 次式，常数对 $X$ 一致。这里仅在最终该式用正权。第一式继续用[非齐次的两行](transport.md)。
