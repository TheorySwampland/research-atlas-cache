# 倾斜首态弱极限的径向质量型和绝对亏损

ising-10，Lacia。固定题面的实际磁切线。依赖本端[对角与一次变化 (1)](../orbit/tangent.md)这项**未证实的额外假设**、t16v [倾斜首态 (1)–(4)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)、[单点定标 (2)–(6)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)、02 [内部双对易子 (3)](../../20261211-ising-c4-02-entropy/review/internal.md)及其候选前提。本稿不假定首态和真面磁点的转动等式，也不假定一次虚移磁点系数已达上盖。

## 记号和结论

采用 t16v 的光向坐标 $a,b,k$，
$$
       2ab=M^2+k^2,\quad A=(a+b)/\sqrt2,\quad
       P=(b-a)/\sqrt2,\qquad \mathcal H=L^2(db\,dk/b;\mathcal K)
$$
在真空补空间成立。$M$ 为内部质量，$\Lambda$ 为内部长度，记 $X=\Lambda^2$。$d\in(1,3/2)$，$\delta=(d-1)/2$，$\rho(dm)=c_d m^{2\delta-1}dm$，$H_0=\int e^{-m^2}d\rho(m)$，按轴二点一规范。令
$$
        r=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad
        l=(\epsilon^{-1}-\epsilon)/\sqrt2,\qquad
        z_\epsilon=U_\epsilon e^{lP}w_r .
$$
沿任意弱收敛子列 $\epsilon\downarrow0$，由[倾斜首态 (4)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)有
$$
     z(b,k)= e^{-b-k^2/(2b)} b^\delta v(b),\qquad
     v(b)=e^{-(b-c)X/2}v(c)\quad(b>c>0).
$$
以 $n(b)=\|v(b)\|^2$。则对每个 $b,c>0$，
$$
 \boxed{\begin{aligned}
     \langle Mv(b),Mv(c)\rangle
          &=bc\,\langle \Lambda v(b),\Lambda v(c)\rangle
            =-bc\,n'((b+c)/2),\\
     \|v(b)\|^2&\le H_0 b^{-\delta},\qquad
      \|Mv(b)\|^2\le \delta H_0 b^{1-\delta}.
 \end{aligned}}                                                     \tag{1}
$$
因而
$$
       j(b)=H_0 b^{-\delta}-n(b)\ge0,\qquad
               j'(b)\le0,\qquad j(\infty)=0 .                       \tag{2}
$$
这里是**未除以参考范数的绝对亏损**。没有推出 $b^\delta j(b)$ 非增。只要在一个 $b>0$ 无亏损，就有全向量强收敛。若该子列不强收敛，则任意 $b>0$ 亏损都严格正。

## 逐带的法向谱上盖

记 $u=u_{\sqrt2}$ 为真面上正高度 $\sqrt2$ 的磁点预测。设 $d_\epsilon=b-\epsilon^2 a$，它与 $k,a$ 强对易。对所有有界 Borel 权 $f$ 有
$$
 \begin{aligned}
 \langle z_\epsilon,f(d_\epsilon,k)z_\epsilon\rangle
      &=\langle u,f(d_\epsilon,k)u\rangle,\\
 \langle\sqrt a\,z_\epsilon,f(d_\epsilon,k)\sqrt a\,z_\epsilon\rangle
      &=\langle\sqrt a\,u,f(d_\epsilon,k)\sqrt a\,u\rangle .
 \end{aligned}                                                       \tag{3}
$$
事实上推进前 $w_r$ 和 $u_r$ 在 $(P,k)$ 上的谱测度与 $A$ 加权谱测度各自完全相同，正是倾斜稿 (1) 的两个 Fourier 变换。乘 $e^{2lP}$ 仍成立。推进后
$$
 U_\epsilon P U_\epsilon^*=d_\epsilon/(\sqrt2\epsilon),\qquad
 U_\epsilon(A-P)U_\epsilon^*=\sqrt2\epsilon\, a,\qquad
 U_\epsilon e^{lP}u_r=u .
$$
最后一式用 $r^2-l^2=2$，或直接在磁谱上代入。这就给出 (3)。没有选取逐质量的谱。

$\sqrt a z_\epsilon$ 一致有界且弱趋 $\sqrt a z$，因为 $a\le\sqrt2 A$。对有界连续测试 $f$，$f(d_\epsilon,k)$ 强趋 $f(b,k)$。故 (3) 的两条式子分别给出 $z$ 相对 $u$ 的逐带范数及 $a$ 型上盖。参考向量为
$$
       u(b,k)= e^{-b-k^2/(2b)} b^\delta v_*(b),\qquad
       v_*(b)=b^{-\delta} I[e^{-m^2/(2b)}]
$$
其中 $I$ 是磁质量嵌入。取消共同密度，对几乎所有 $b$ 有
$$
 \begin{aligned}
       n(b)&\le\|v_*(b)\|^2=H_0 b^{-\delta},\\
       \|M v(b)\|^2+k^2 n(b)
           &\le \|M v_*(b)\|^2+k^2\|v_*(b)\|^2
                    \qquad\text{对几乎所有 }k .
 \end{aligned}
$$
沿这些 $k$ 趋零，得第二项上盖，因 $\|Mv_*(b)\|^2=\delta H_0 b^{1-\delta}$。这一步不能把第一项的不等式直接从第二项相减。

## 质量型的精确等式

令 $\mathfrak m(f,g)=\langle Mf,Mg\rangle$。对每个 $b>0$，$v(b)$ 在 $\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 中，且按该图范数关于 $b$ 光滑。具体地，先取更小的一个好点 $b_0$，由半群式使 $v(b_0)$ 也在长度图域。由内部双对易子稿，$e^{isX}$ 保共同型域，图范数增长至多线性。将 $e^{-(b-b_0)x/2}$ 在负半轴光滑切断后作 Fourier 积分，可在 $b>b_0$ 的紧段逐次微分。因此前节两条上盖在每点都成立。

固定 $s>0$ 取
$$
     H(t)=\mathfrak m(v(s+t),v(s-t)),\qquad |t|<s .
$$
由 $\tfrac12[X,[M^2,X]]=4X$ 有
$$
 \begin{aligned}
   4H''(t)&=\mathfrak m(X^2 f,g)-2\mathfrak m(Xf,Xg)
                                      +\mathfrak m(f,X^2 g)\\
           &=-8\langle \Lambda f,\Lambda g\rangle
             =-8\|\Lambda v(s)\|^2,\qquad
                f=v(s+t),\quad g=v(s-t).
 \end{aligned}
$$
这里双交换按型使用，可直接在 $\mathfrak m(e^{iuX}f,e^{iuX}g)$ 的二次多项式中求两次导数，所需向量均已在共同图域。由于 $\delta<1$，(1) 的质量上盖给 $H(t)\to0$ 在 $t\to\pm s$ 两端都成立。故
$$
                     H(t)=(s^2-t^2)\|\Lambda v(s)\|^2.
$$
这也排除了可能的虚线性项。由 $n'(s)=-\|\Lambda v(s)\|^2$ 即得 (1)。再代 $b=c$ 得 (2)。

## 单个谱带决定是否强收敛

$n(b)$ 是长度平方正测度的 Laplace 变换，在正半轴实解析。若 $j$ 有一点为零，由 (2) 和实解析性处处为零。这样 $\|z\|=\|u\|$，而 (3) 给每个原向量相同的范数，得到强收敛。反向若强收敛，积分权严格正，(2) 必处处取等。还可把单点换成如下任一条件。

* 某个非零连续紧支测试 $f(b,k)$，支撑在 $b>0$，使 $f(d_\epsilon,k)z_\epsilon$ 强收敛。
* 某个这样的 $f$ 使 $f(d_\epsilon,k)\sqrt a\,z_\epsilon$ 强收敛。

确实第一项使普通逐带上盖在一个开片等号。第二项使 $a$ 的上盖在一个开片等号。由 (1)–(2)，去掉公共因子后 $2ba$ 加权的谱亏损为
$$
                       -b^2 j'(b)+k^2 j(b) .
$$
两项非负，在开片内可取 $k\ne0$。因此也得到一点亏损为零。反向若 $j=0$，两类向量都由总范数取等而强收敛，乘测试仍成立。相同论证允许先在任一这样的探针上证明相对紧，再取子列。

## 强极限给出的第二份等距嵌入

设某条子列强收敛。按 t16v [单点定标 (5)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)记
$$
            c_S=\mathbf1_{\Lambda\le S}e^{b\Lambda^2/2}v(b).
$$
由 $n(b)=H_0 b^{-\delta}$ 和 Laplace 唯一性有
$\|c_S\|^2=\rho([0,S])$。相容性给出等距嵌入 $W:L^2(\rho)\to\mathcal K$，
$$
    W\mathbf1_{[0,S]}=c_S,\qquad
    W e^{-bR^2/2}=v(b),\qquad
    \mathbf1_{\Lambda\le S}W=W\mathbf1_{R\le S}.
$$
由 (1) 的混合式，在任意有限 Gaussian 线性组合上有
$$
 \boxed{\quad
      \langle MW f,MW g\rangle=\int\overline{f'(R)}g'(R)\,d\rho(R).
 \quad}                                                            \tag{4}
$$
按质量图闭包继续成立。只知 (4) 并不说明 $\operatorname{Ran}W$ 约化 $M$。

磁质量嵌入在参考长度坐标中为 $L=I\mathcal B^*$，沿用单点定标的符号。$L$ 有相同的质量型，在长度上只有 $\mathbf1_{\Lambda>S}L\mathbf1_{R\le S}=0$。若 $q$ 是单点定标的归一系数，则对所有 $S>0$，
$$
      \frac{\operatorname{dist}(c_S,L L^2([0,S],\rho))^2}
           {\rho([0,S])}=1-|q|^2 .                                 \tag{5}
$$
这来自该稿 (5) 首式。任一条 $S$ 列的相对误差趋零即可回到该稿的取等结论。甚至右侧的目标长度区间可换成 $[0,(1+\epsilon_S)S]$，其中 $\epsilon_S\to0^+$。确实对 $T=(1+\epsilon_S)S$，$c_T-c_S$ 的范数等于 $\rho((S,T])^{1/2}$，而 $c_T$ 向 $L L^2((S,T],\rho)$ 的投影范数为 $|q|\rho((S,T])^{1/2}$。故放宽目标只改变相对平方误差 $O(\epsilon_S)$。

本页把缺口拆成一个谱带上的紧性，以及强收敛后两份嵌入的比较。这里没有把弱极限的质量型等式当成其范数不损失的证明，也没有把梯度、内质量和磁质量三个空间混同。若两项都解决，沿用 t16v [单点定标 (6)–(7)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)回到整场选择。
