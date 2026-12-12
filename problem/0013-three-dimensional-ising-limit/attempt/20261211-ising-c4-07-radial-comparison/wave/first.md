# 两动量配对在位置方向的一阶导数

使用 [06 的有号一阶矩 (1)](../../20261211-c4-06-exterior-response/light/first.md)、[02 双动量 (1)](../../20261211-ising-c4-02-entropy/pairing.md)和[内部测度](../../20261211-ising-c4-08-even-spectrum/ward/measure.md)。其伸缩不变概率与增广网的上游假设照旧。记 $G(f)=\int f(x)\mu(dx)$、$\nu(t)=1-G(e^{itx})$、$A=\pi D/4$，其中 $D$ 为无迹应力质量谱系数。$J$ 不在本页公式中出现。

## 结论

令 $p,r\ne0$，$a=\max(|p|,|r|), b=\min(|p|,|r|)$。则
$$
 \boxed{\displaystyle
  \langle Z_p,G(x e^{i(p-r)x}) Z_r\rangle
             = i A(p-r)\frac{b}{a^2}\mathbf1_{pr>0}.
 }                                                                  \tag{1}
$$
取正长度紧带时 $G(x)=0$。本式按 $G(x(e^{i(p-r)x}-1))$ 去截断，绝对收敛。因而也得到
$$
 \left.\frac{d}{dt}\right|_{t=p-r}
                \langle Z_p,\nu(t) Z_r\rangle
             = A(p-r)\frac{b}{a^2}\mathbf1_{pr>0}.
$$
这里绝不能在求导时令输入波随传递动量改变。

## 分布核

记 (1) 左侧为 $K(p,r)$。由 $|x(e^{i(p-r)x}-1)|\le |p-r|x^2$，有
$$
            |K(p,r)|\le |p-r|\|\Lambda Z_p\|\,\|\Lambda Z_r\|
                   \le C |p-r| |p r|^{-1/2}.                       \tag{2}
$$
取导也用同一上盖，先减纯线性项。$\Lambda Z_p$ 在不穿零时连续，由[02 的长度核 (3)](../../20261211-ising-c4-02-entropy/contact.md)。内部实结构与横反射的复合是反酉，保持 $Z_s$，将 $G(xe^{itx})$ 变号，故 $K$ 纯虚。由伴随关系交换两变量变号。伸缩换元使 $K$ 为零次齐次。

固定 $r\ne0$，$K(p,r)$ 在 $p\to0$ 有共同的有限极限。先用 $Z_p=Z-v_p$，$\|v_p\|=O(\sqrt{|p|})$，故 $v_p$ 的部分由 $\|\Lambda Z_r\|$ 控制到零。在 $Z$ 的部分，长度 $\Lambda$ 近零用 (2) 型上盖，$\mathbf1_{0<\Lambda<1}\Lambda Z$ 为平方可积。大长度用 $|G(xe^{itx})|\le\Lambda$ 和 $\mathbf1_{\Lambda\ge1} Z$ 平方可积即可。由支配收敛得到所述极限。

下文令 $g(x)=\int\varphi(p)e^{ipx}dp,\ h(x)=\int\psi(r)e^{irx}dr$ 均光滑紧支且避开零。用 [06 有号一阶矩](../../20261211-c4-06-exterior-response/light/first.md) 极化，得
$$
 \int\!\!\int\overline{\varphi(p)}\psi(r)\,p^2r^2 K(p,r)\,dp\,dr
       =-c\int\frac{\overline{g'}h'}{x^3}\,dx
          +4c\int\frac{\bar g h}{x^5}\,dx,\qquad c=3D/4.            \tag{3}
$$
确实，左侧先在 $\Lambda$ 的正紧带按 $B_g(x)=-\int\varphi(p)p^2e^{-ipx}Z_p\,dp$ 展开。该截断与 $\mu$ 强对易，零长度部分 $\mu$ 只支在 $x=0$，不贡献一阶矩。用 06 的绝对一阶矩和 (2) 在两种表达式中分别去掉截断。右侧用一次分部积分。因支撑离零，对 $x^{-3},x^{-5}$ 可分别用 $(\operatorname{pv}1/x)''/2$ 与 $(\operatorname{pv}1/x)^{(4)}/24$。按 $\int e^{i\omega x} \operatorname{pv}(1/x)\,dx=i\pi\operatorname{sgn}(\omega)$，$\omega=r-p$，(3) 右侧的动量核为
$$
       \frac{i\pi c}{6}\big((r-p)^2+3pr\big)(r-p)|r-p|
                =\frac{iA}{2}(r^3-p^3)|r-p|.
$$

## 清除坐标轴上的多项式

在刚得的核中加入只影响轴上分布的项，取
$$
    L(p,r)=\frac{iA}{2}\big((r^3-p^3)|r-p|+
             p^3|p|-r^3|r|-|p|^3r+|r|^3p\big).
$$
增加的各项对某一变量是多项式。直接分象限展开得 $L=iA\,p^2r^2(p-r)b/a^2$ 于同号，异号为零。令 $F(p,r)=p^2r^2 K(p,r)-L(p,r)$，在两轴上连续补零，且固定另一变量时在零的一阶导数为零。$F$ 反对称，分别增长至多 $O((1+|p|)^{5/2})$ 或 $O((1+|r|)^{5/2})$。由 (3)，它的 Fourier 变换支在两轴并。

详细给出插值步骤。支在两轴的温和分布有统一有限阶，乘足够高次的两坐标幂之积后为零。例如将测试在轴的 $\epsilon$ 邻域外截去，固定紧集上剩余项在有限阶半范数下趋零即可。故存在整数 $m\ge2$ 使 $\partial_p^{m+1}\partial_r^{m+1} F=0$，等价于对两变量分别去掉次数 $m$ 的多项式插值后得零。后者可先用平滑卷积再局部一致取极限。固定 $p$ 的一份插值余项，所得是 $r$ 多项式，增长上盖使其次数至多二。再取 $r$ 的二次插值余项，所得必为 $p$ 多项式，增长同样降至二。两方向均可使用任意三个相异节点。

因此对任何消去至二次多项式的有限点值组合，$F$ 关于剩余变量都为至多二次多项式。由零点的值和一阶导数，这个多项式只有二次项。对 $r\ne0$，取 $F(p,r)-r^2F(p,1)$。任意消去二次以下及二次项的 $p$ 点值组合都消灭此差，故它也是 $p$ 多项式，仍只留二次项。取 $p=1$ 得
$$
           \frac{F(p,r)}{p^2r^2}=u(p)-u(r),\qquad
                    u(p)=\frac{F(p,1)}{p^2}\quad(p\ne0).
$$
由前述共同端点极限，$u$ 在零处有共同有限极限。左侧为零次齐次，故将 $(p,r)$ 同时缩到零时不变，右侧却趋零。这给 $F=0$，即证 (1)。

本式是额外的压缩检验。对 [08 的角矩阵](../../20261211-ising-c4-08-even-spectrum/pair.md)，同号情形取 $p=a>r=b>0$、$t>0$。该稿中 $k\lambda$ 换成独立传递 $t\lambda$ 后，$l=a+b$，相应配对为
$$
 \frac2\pi\langle Z_a,\nu(t)Z_b\rangle
      =\frac{t^2}{l+t}+\frac{2Dab\,t^2}{l(l+t)^2}
                    -\frac{4a t^3+4ab t^2}{(l+t)^3}.
$$
在 $t=a-b$ 的导数正为 $D b(a-b)/(2a^2)$。异号 $p=a,r=-b$ 时相应的两交叉系数重算得
$$
 \frac2\pi\langle Z_a,\nu(t)Z_{-b}\rangle
      =\int_0^\infty e^{-l\lambda}
           \left[\left(\frac{1}{\lambda^2}+\frac{l}{\lambda}\right)
                   (1-(1+t\lambda)e^{-t\lambda})
                     -2l t^3\lambda^2 e^{-t\lambda}\right]d\lambda
      =\frac{t^2(l-t)^2}{(l+t)^3}.
$$
在 $t=l$ 的导数为零。以上核验没有把 (1) 单独当作足以排除非零尾项的判据。
