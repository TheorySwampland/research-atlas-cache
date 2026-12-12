# 真长度前沿的普通时间极限

Lacia，ising-max-02。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线，增广网，取光向内部正质量空间 $\mathcal K$。采用本端[截锥两参数 (2)](../ray/chord.md)（`cf9884c6`）、[余弦传播](../loss/threshold.md#热核给内部测试)（`d1fd14a0`）、[整锥模群坐标](../ray/speed.md#用整锥模群平凡化正质量谱)（`43fb7566`）中标准部分的表示、07 [整锥标准项](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)和[截锥酉的参数平均 (5)](../../20261211-ising-c4-07-radial-comparison/metric/front.md)及其候选前提。使用截锥两参数稿末段所许的增广网版本。下文不要求整个未来锥标准、有限模期望、原磁质量绝对连续或事先知道反向速度。08 同期独立得到驻相的时间平均式。

## 结论

$M>0$ 是内部质量，$\Lambda$ 是真长度。记 $\Pi_+$ 为整未来锥标准部分投影，按该部分整锥模伸缩的平凡化把 $\Pi_+v$ 写成 $v_+(m)\in L^2(\mathbb R_+,dm;\mathcal N_+)$，质量为乘法，内部模酉 $e^{isD_m}$ 作用为 $e^{s/2}v_+(e^s m)$。下文
$$
            {\cal R}_+ v(u)=(2\pi)^{-1/2}\int_0^\infty
                                   e^{ium} v_+(m)\,dm
$$
按二次极限读。对全部 $v\in\mathcal K$ 和每个实 $\ell$，
$$
 \boxed{\quad
   \lim_{t\to+\infty}
         \|\mathbf1_{\{\Lambda>t+\ell\}} e^{-itM}v\|^2
               =\int_\ell^\infty\|{\cal R}_+ v(u)\|^2\,du .
       \quad}                                                        \tag{1}
$$
同式可取 $\ge$。余下的 $\|(1-\Pi_+)v\|^2$ 全在偏移 $-\infty$。换成 $e^{itM}$ 时用过去标准项，坐标由楔共轭搬运，并将 Fourier 号换成负。式 (1) 是**单支压缩**，一般不是单支上的投影值测度。时间极限是普通极限，门槛可同时趋向所列实数。

## 第一部分　由模酉读出平均值

对 $b(q,m)\in C_c^\infty((0,\infty)^2)$，记
$$
   S_T(b)=T^{-1/2}\int E_\Lambda(d\lambda)\,
                        e^{-i\lambda M} b(\lambda/T,M)
                      \qquad(T\ge1).
$$
按左端长度、右端质量的次序，得到
$$
 \boxed{\quad
       \lim_{T\to\infty}\|S_T(b)v\|^2
           =\frac1{2\pi}\int_0^\infty
                  \left\|\int_0^\infty b(q,m)v_+(m)\,dm\right\|^2dq .
    \quad}                                                         \tag{2}
$$

### 定义与上盖

在 $j\le\lambda<j+1$，$j\in\mathbb N$，先把 $e^{-ijM}$ 留在右端，其余核用乘一枚固定光滑平台后关于 $\lambda-j$ 的 Fourier 级数定义。单段范数上界为常数乘该段略大固定邻域中标量核及其前两阶 $\lambda$ 导数上确界，因两次分部给绝对可和的乘积算子展开。原写法对应固定紧质量段，$e^{-i(\lambda-j)M}$ 的两阶导数有共同上盖。各段输出正交，因而 $S_T(b)$ 范数统一受 $C\sum_{k\le2}\|\partial_q^k b\|_\infty$ 控制，常数允许依赖支撑。这样的定义与任意绝对可积的分离变量表示相容，例如可先在每个长度段以投影分割取阶梯逼近，再用上述展开控制误差。以下的光滑参数积分也可先在段上取 Fourier 系数后再积分。

### 驻相

写
$$
   \phi(x,m)=\frac{e^{i\pi/4}m}{\sqrt{\pi x}} b(2xm,m),\qquad
   U_t=e^{itM^2}e^{i\Lambda^2/(4t)}.
$$
有算子范数逼近
$$
               S_T(b)=\int_0^\infty U_{Tx}^* \phi(x,M)\,dx+o(1).
                                                                    \tag{3}
$$
确实右侧标量核相位为 $-T(xm^2+q^2/(4x))$，$q=\lambda/T$。驻点 $x_0=q/(2m)$，正相位二阶导数为 $2m^2/x_0$，故主项为 $T^{-1/2} e^{-i\lambda m} b(q,m)$。说明余项在算子范数可用。在包含所有可能驻点参数的正紧 $q$ 段，作单调换元 $s=m(x-x_0)/\sqrt x$，正相位为 $qm+s^2$。振幅变成一致光滑紧支族，在零点恰为 $\sqrt{x_0}\phi(x_0,m)/m$。Gaussian Fourier 公式给积分主项 $e^{-i\pi/4}\sqrt{\pi/T}$ 乘零点值，误差由 Fourier 端 $|e^{i\xi^2/(4T)}-1|\le \xi^2/(4T)$ 给 $O(T^{-3/2})$，对 $q$ 的前两阶导数亦然。放回 $e^{-i\lambda m}$ 后前两阶 $\lambda$ 导数仍是同阶。在稍大正紧段外，$|\partial_x(xm^2+q^2/(4x))|\gtrsim1+q^2$ 于振幅支撑，先作 $\lambda$ 导数再分部多次可得 $O_N(T^{-N}(1+q)^{-N})$。按单位段范数平方求和即得 (3)。

由截锥两参数稿 (2)，右侧的范数平方趋于
$$
 \iint\langle\phi(x,M)v,\ e^{i\log(x/y)D_m}\Pi_+\phi(y,M)v\rangle dx\,dy
       =\int_0^\infty\left\|\int_0^\infty
             x^{-1/2}\phi(x,n/x)v_+(n/x)\,dx\right\|^2dn .
$$
这里可先用 $x$ 的有限阶梯函数、各段固定的质量乘子，按 $L^1(dx;L^\infty_m)$ 逼近，因每份 $U$ 酉。内积右线性。换元 $m=n/x,\ q=2n$ 即得 (2)，无需在 $U_{Tx}$ 的中间插入 $\Pi_+$。

### 从壳到时间平均

给定 $g\in C_c^\infty(\mathbb R)$，$\chi\in C_c^\infty(0,\infty)$。先限 $v$ 在正紧质量上，取 $\eta$ 为该段上恒一的光滑内窗。对 $s$ 用酉 Fourier 变换，核取负号。则
$$
  \mathcal F_{s\to\omega}
       [T^{-1/2}\chi(\Lambda/T)g(\Lambda-s)e^{-isM}v]
         = e^{-i\omega\Lambda} S_T(b_\omega)v,\qquad
        b_\omega(q,m)=\chi(q)\widehat g(-\omega-m)\eta(m).
$$
按上述单位段表示换序即可，$s$ 支在有限段内。(2) 的范数上盖对 $\omega$ 迅降。两次用 Plancherel 得
$$
 \begin{aligned}
   \lim_{T\to\infty} T^{-1}\int
       \|\chi(\Lambda/T)g(\Lambda-s)e^{-isM}v\|^2ds
     &=\|\chi\|_2^2\int |g(u)|^2\|{\cal R}_+v(u)\|^2du .
 \end{aligned}                                                       \tag{4}
$$
具体在 (2) 中 $\int\widehat g(-\omega-m)v_+(m)dm$ 正是 $\int e^{i\omega u}g(u){\cal R}_+v(u)du$，其 $\omega$ 积分的 $2\pi$ 与 (2) 的分母抵消。$g$ 支紧，故左端把 $\chi(\Lambda/T)$ 换为 $\chi(s/T)$ 的误差为 $O(1/T)\|v\|^2$。这样 (4) 可按普通范数稠密性撤质量限制，任意固定紧支连续 $g$ 也成立。

## 第二部分　不需要时间平均

第一份长度低投影记为 $P_d=\mathbf1_{\Lambda\le d}$，$d\ge0$。在第二份 $\mathcal K$ 定义另一份长度的低投影，
$$
        \operatorname{ran}\widetilde P_d=
            \bigcap_{\epsilon>0}
                \overline{M(\operatorname{ran}P_{d+\epsilon}
                                    \cap\operatorname{Dom}M)} .
$$
它右连续，且并稠密。确实先对任一质量一阶图向量作紧时间偶光滑卷积 $\psi(\delta M)$，$\psi(0)=1$。每一固定 $\delta>0$ 从普通空间到质量图有界。再把它的输入截到 $P_d$，由余弦传播输出仍有有限长度。先放开 $d$，再送 $\delta\downarrow0$ 得图稠密，$M$ 无核使像稠密。记相应长度为 $\widetilde\Lambda$。

令
$$
     {\cal D}=\begin{pmatrix}0&M\\M&0\end{pmatrix},
             \qquad X=\operatorname{diag}(\Lambda,\widetilde\Lambda).
$$
则 $e^{-it{\cal D}}$ 在 $X$ 上速度至多一。对第一份输入，余弦结论已知，正弦部分写为 $M\int_0^t\cos(sM)ds$，积分像在 $\operatorname{Dom}M$，长度至多扩 $|t|$。对第二份先取 $M u$，$u\in P_d\mathcal K\cap\operatorname{Dom}M$，余弦部分为 $M\cos(tM)u$，正弦部分由 $-\partial_t\cos(tM)u$ 得第一份长度上界，差商后由右连续撤余量。对闭包和右连续交取极限即得。

故以下投影随 $t$ 增大而下降，
$$
      B_t(\ell)=e^{it{\cal D}}\mathbf1_{X>t+\ell}e^{-it{\cal D}}
                         \downarrow B(\ell)\quad\text{强}.
$$
$B(\ell)$ 随 $\ell$ 单调，且 $e^{is{\cal D}}B(\ell)e^{-is{\cal D}}=B(\ell-s)$。因而 $B$ 强连续，不含有限跳点。又 $B(\ell)\le\mathbf1_{X>\ell}$，故大正端趋零。令 $J_\pm v=(v,\pm v)/\sqrt2$，直接计算
$$
 \begin{aligned}
 \|\mathbf1_{\Lambda>t+\ell}e^{-itM}v\|^2
    &=\langle J_+v,B_t(\ell)J_+v\rangle\\
    &\quad+\langle J_+v,B_t(\ell)e^{2it{\cal D}}J_-v\rangle .
 \end{aligned}
$$
第二项趋零，因为先在固定左槽把 $B_t$ 强换为 $B$，再用
$B(\ell)e^{2it{\cal D}}=e^{2it{\cal D}}B(\ell+2t)$。由此单份尾有普通极限且极限对 $\ell$ 连续。其大正端趋零，所以紧窗的普通极限由 (4) 确定，先取相邻尾之差，再逼近连续窗。于是 (1) 成立。过去锥论断以楔共轭搬运，保持实际长度、质量。该论证没有把半波本身假定为速度一的局域群。

特别，$v\perp\Pi_+\mathcal K$ 时 $e^{-itM}v$ 在 $\Lambda-t$ 的**每份右半轴**上都消失。下一页[光轴](axis.md)使用这一方向及标准部分的精确值。
