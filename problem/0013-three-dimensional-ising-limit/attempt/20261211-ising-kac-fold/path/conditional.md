# 窄带可见的原子能量须有条件密度

沿用[固定倍窄带 (1)–(8)](strip.md)的候选推导。取任意一份弱聚点及其标记空间 $\mathcal K$。记 $s=(x-r_\epsilon)/\tau$ 为放大的纵坐标，$y$ 为标记横位置。在光向位置的共同谱上置
$$
        e=b\lambda(\{y\}),\qquad
        \gamma=(y,\rho_y),\qquad
        \rho_y(dz)=b\mathbf1_{\{z\ne y\}}\lambda(dz).
$$
$e$ 是标记位置本身的光向能量。$\gamma$ 记录位置和它以外的完整光向能量。前稿的 $\widetilde Q(ds)$ 是 $\mathcal K$ 上的正算子值测度，总量至多一，与 $\gamma$ 的乘法强交换，且
$$
           \widetilde Q(K+l)=e^{il e}\widetilde Q(K)e^{-il e}.
$$
这里不假定它为投影值，也不假定总量为一。

## 结论

对任一 $\zeta\in\mathcal K$，取其 $(\gamma,e)$ 联合谱测度的条件分解
$$
   d\nu_\zeta(\gamma,e)=d\sigma_\zeta(\gamma)\,d\eta_\gamma(e),
       \qquad
      d\eta_\gamma(e)=w_\gamma(e)de+d\eta_\gamma^{\rm s}(e),
$$
其中 $\eta_\gamma$ 为概率。位置和有限正测度构成标准 Borel 空间，条件分解存在。$w_\gamma$ 可由区间上的有理半径差商取联合可测版本。记 $K$ 为有限 Lebesgue 长度的纵坐标 Borel 集。则
$$
 \boxed{\quad
 \begin{split}
   \langle \zeta,\widetilde Q(K)\zeta\rangle
     \le \int\min\left\{
              \int_0^\infty w_\gamma(e)\,de,\
                 C |K|\left(\int_0^\infty\sqrt{w_\gamma(e)}\,de\right)^2
                    \right\}\,d\sigma_\zeta(\gamma) .
 \end{split}\quad}                                                  \tag{1}
$$
第一项亦用于 $K=\mathbb R$。特别任一 $\gamma$ 条件下的奇异部分在每个固定倍窄带中都无贡献。此处的奇异性判据取的是 **给定位置与全部外部能量以后** 的一维谱。

把 $\zeta$ 取成前稿的 $\sqrt{g(y)}\,\iota\phi$，$g$ 非负有界连续，$\phi\in\mathcal H$，即可将前稿 (1) 右侧换成 (1) 的右侧，$|K|=2L$。$\nu_\zeta$ 是先取 $\phi$ 的剖面谱，再按 $g(y)\lambda(dy)$ 取标记而得的联合有限测度。以下限制立即可用。

* 若 $0<p=\lambda(\{y\})<1$ 且 $p$ 只能取某个固定 Lebesgue 零测集中的值，则这一部分不可见。确实 $e=p\,\rho_y(\mathbb R)/(1-p)$，固定外部能量后仍是零测集，按 $p\le1-1/n$ 分段即可。更一般地，允许零测集按 $\gamma$ 选择，只要求相应事件可测。$p=1$ 不在这一推论内。
* 若 $b\le B$ 且 $p$ 在 $[0,1-c]$ 中一段长度 $l$ 的区间内，$c>0$，则这一谱段的二次读数至多是该段标记质量的 $C |K| B l/c^2$ 倍。此处先把输入截到所给谱段，未将不同谱段的幅度平方直接相加。
* 对任意 $0<\theta<1$，还有
$$
 \boxed{\quad
    \limsup_{\epsilon\to0}\sup_r
       \int_{\{|x-r|\le L\tau\}}g(y)|J_\epsilon\phi|^2\,d\mu
       \le C_\theta L^\theta
         \left\langle\phi,b^\theta
               \left(\sum_{y\ {\rm atom}} g(y)\lambda(\{y\})^{1+\theta}\right)
            \phi\right\rangle .
 \quad}                                                            \tag{2}
$$
对 $L$ 大时，可与[前稿 (1)](strip.md)并用。若 $\phi$ 的 $b$ 支撑紧，所有右侧均有限。

## 一段谱

设 $\zeta$ 的 $e$ 谱在长度 $l>0$ 的区间上。取 Schwartz 函数 $h$，Fourier 变换在 $[-1,1]$ 上为一。按谱差的支撑和协变性，
$$
     \langle\zeta,\widetilde Q(K)\zeta\rangle
       =\int_{\mathbb R} l h(lt)
                      \langle\zeta,\widetilde Q(K+t)\zeta\rangle dt .
$$
可先将输入向量的谱按有限小段量化，每段上相位用某个段内值代替，再由积分核可积性去近似。于是
$$
      \|\widetilde Q(K)^{1/2}\zeta\|^2
                       \le C l |K|\|\zeta\|^2 .                    \tag{3}
$$
这里用 $\int\langle\zeta,\widetilde Q(K+t)\zeta\rangle dt\le|K|\|\zeta\|^2$。同式对零长谱段取极限。按不交区间分解谱再用三角不等式，得到
$$
        \|\widetilde Q(K)^{1/2}\zeta\|
            \le C^{1/2}|K|^{1/2}
                      \sum_i |I_i|^{1/2}\|\mathbf1_{\{e\in I_i\}}\zeta\|
                                                                    \tag{4}
$$
只要求各 $I_i$ 覆盖该向量的谱测度。若谱集中在 Lebesgue 零测集，可用总长度任意小的区间并覆盖，Cauchy 后费用趋零。

为让零测集随 $\gamma$ 变动，取 $\zeta$ 的谱集中在可测集 $\mathcal N$，其几乎每条 $\gamma$ 截面均为一维零测集。对 $0<\delta<1$，在每个这样的截面上可选一个总长度小于 $\delta$ 的有限个有理端点开区间之并，使之有 $\eta_\gamma$ 质量大于 $1-\delta$。按可数枚举取第一份合格者，即得 $\gamma$ 空间上的可测分割。$\widetilde Q(K)$ 与各分片强交换，所以不同片的平方可以相加。片内按 (4) 用所选区间之并，余下不足 $\delta$ 的质量用算子范数一。由此
$$
          \|\widetilde Q(K)^{1/2}\zeta\|^2
                \le 2(C|K|+1)\delta\|\zeta\|^2 .
$$
送 $\delta\to0$ 再穷尽 $K$ 得整个奇异部分消去。联合可测的奇异承载集可取条件测度的对称上密度为无穷处，由一维测度微分定理。故剩余的第一上盖是 $\int w_\gamma de$，可在任意 $\gamma$ 分片上使用。

## 条件密度

先只留绝对连续部分并截 $0\le e\le D$。对固定有限区间分割 $I_i$，将 $\gamma$ 空间按递增的有限分割细化至全部 Borel 信息，在每个分片使用 (4) 并将所得平方相加。对每个 $i$，条件均值逼近给极限
$$
      C |K|\int\left(
            \sum_i |I_i|^{1/2}\left(\int_{I_i} w_\gamma(e)de\right)^{1/2}
                    \right)^2d\sigma_\zeta(\gamma)
$$
作为上盖。确实平方根将一次均值收敛转成二次收敛，只需有限个 $i$。再对 $[0,D]$ 作嵌套等宽细分。括号内是 $w_\gamma$ 的网格平均开平方后积分，收敛到 $\int_0^D\sqrt{w_\gamma(e)}de$，平方由 $D$ 上盖。取 $D\to\infty$，左侧按谱逼近，右侧单调收敛。可在任意 $\gamma$ 分片上取这条上盖，与前一节的第一上盖逐片取小，得 (1)。

最后用 (3) 和范数一，在 $e\asymp2^j/L$ 各档上花 $C\min(1,2^{j/2})$。对向量范数的和作带 $2^{j\theta}$ 的 Cauchy，另一因子平方为 $\sum_j\min(1,2^j)2^{-j\theta}<\infty$。$e=0$ 已消去，故 (2) 成立。取回原纵条时先用在 $[-L,L]$ 等于一、在稍大区间外为零的连续窗，上盖按稍大区间长度计算，再令其长度趋于 $2L$。横向截断和任意移心同[前稿末节](strip.md)。
