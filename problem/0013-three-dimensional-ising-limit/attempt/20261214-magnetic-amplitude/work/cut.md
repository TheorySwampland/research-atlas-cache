# 单磁荷下只用最近邻两种方向的正和

采用[固定剪切标尺 (1)–(2)][unit]、[单磁伸缩荷 (1)–(6)][flux]、[原格磁矩的旋转余幂 (1)–(6)][rot]、[单磁有号首项 (2)][rank]及其候选输入。本页的切口公式本身不需要 C。用
$$
 P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2,\qquad
 D=P_3-\tfrac12(P_1+P_2),\qquad
 \ell(U)=\lim_{|z|\to\infty}\frac{E[U\sigma_z]}{G(z)} .
$$
$\ell$ 作用在奇读数上。记非负整数 $n,m$ 的表和一张横面上的和为
$$
 \begin{aligned}
    K(n,m)&=\sum_{|x_3|=n,\ |x_1|=m}
                    \ell\big(\sigma_0(P_3-P_1)(x)\big),\\
    L(n)&=\sum_{x_3=n}\ell(\sigma_0 D(x)).
 \end{aligned}
$$

## 结论

$K$ 反对称，在 $n>m$ 时逐格求和的每一项均非负。令
$$
    \boxed{\quad F(R)=\frac{2}{l_D}
               \sum_{n>R,\ m\le R} K(n,m)
          =-\frac2{l_D}\left[L(0)+2\sum_{1\le n\le R}L(n)\right].\quad} \tag{1}
$$
两式对每个 $R\ge1$ 均绝对收敛。只用了一枚磁点和远磁腿、两个最近邻方向。$l_D>0$ 是固定常数。取[单磁稿 (1)][flux]的 $A,d$，
$$
    A(x)=-\widehat x^\top\ell(B(x)\sigma_0)\widehat x,\qquad
    d(R)=3R^3\sum_{|x|>R}|x|^{-3} A(x),\quad \widehat x=x/|x|.
$$
有与 $R$ 无关的 $\epsilon>0$ 使
$$
 \boxed{\begin{aligned}
      F(R)&=\int_0^\infty e^{-v}d(Re^v)\,dv+O(R^{-\epsilon}),\\
      n L(n)&=\frac{l_D}4\left[
                       d(n)-\int_0^\infty e^{-v}d(ne^v)\,dv\right]
                              +O(n^{-\epsilon}) \qquad(n\to\infty).
 \end{aligned}}                                                       \tag{2}
$$
第二行不靠对第一行的幂误差作差。它将单层的有号量写成同一个正和的未来平均与当前值之差。

(1) 的符号沿用[逐站定号的磁荷版本][flux]。确实 $x_3^2>x_1^2$ 时用两张斜镜和远端轨道平均即得 $\ell(\sigma_0(P_3-P_1)(x))\ge0$。逐格绝对值至多 $C(1+|x|)^{-3}$，见下节。交换第一、三坐标得反对称。先求 $n\le R$ 的行和，$m\le R$ 的部分互消，其余反向，再用第一、二轴的对称性得 (1)。

## 单端旋转的幂误差

置 $T(x)=\ell(B(x)\sigma_0)$，$B_{ii}=-(P_i-\bar P)/l_D$，其余分量按[标尺 (1)][unit]。$T$ 对称无迹。由[单磁稿][flux]的两个分离小壳，$|T(x)|\le C|x|^{-3}$。在 $|x|\asymp R$，任意 $O\in O(3)$，$|x'-Ox|\le 4$，有
$$
                T(x')=O T(x)O^\top+O_{\rm err}(R^{-3-\eta})         \tag{3}
$$
对某个 $\eta>0$。取 $r\asymp R^{1-\mu}$，以[旋转稿 (3)–(6)][rot]的真球面二阶权 $U_r(H)$ 代替 $a_r B:H$。其条件预测误差在半径 $cR$ 外至多
$$
           C R^{-3}\big[(r/R)^\zeta+r^{-\epsilon_3}\big]\|H\|.
$$
这里已利用交叉槽的 $b_r/a_r=1+O(r^{-\epsilon_3})$，且可再留一层固定缓冲取上确界。加近磁点的壳，乘磁荷仍有同阶误差。该球面权的外壳范数也因此为 $O(R^{-3})$。

再以距离 $Z=R^{1+\nu}$ 的磁根代替远磁荷，其位置与另一构形一起转动。远根向半径为 $Z/8$ 的小壳预测，付 $C g_Z$。用[有号首项][rank]于两枚本地壳代表之积，误差 $O(R^{-3}(R/Z)^\zeta)$。对转动前后带远根的 $U_r(H)\sigma_0$，剩下四枚磁点，最小间距 $\gtrsim r$。由[旋转稿 (1)][rot]，四点矩误差至多 $C Z^{-\epsilon_0} g_r^4$。球权归一和远根分母给总误差
$$
             C Z^{-\epsilon_0} r^{-3}(g_r/g_Z)^2 .
$$
远根分母自身按两点旋转也只有相对幂误差。先取 $\mu,\nu$ 足够小，使旋转稿的尺度条件成立且 $3\mu+2b(\mu+\nu)<\epsilon_0$，最后除以同一 $a_r$，因 $|a_r|\gtrsim1$ 得 (3)。同样说明格取整无影响。

对中心差一步，$T(x)$ 的一次改变量有 $O(R^{-4})$ 上盖。确实先平移全部构形，磁荷相同，只移动 $\sigma_0$，其在 $cR$ 壳上的差至多 $C g_R/R$，再用另一壳的 $C R^{-3}$。因此可以令
$$
       a(v)=4\pi e^{3v} A(e^v e_3)
$$
按轴上相邻整数线性插值 $A$，$a$ 在 $v\ge0$ 上有界且一致 Lipschitz。轴上 $T$ 由保轴格对称决定。由 (3) 及 $D=-3l_D B_{33}/2$，
$$
 \ell(\sigma_0 D(x))=
       \frac{9l_D}{16\pi}|x|^{-3}a(\log|x|)
                  \left(\widehat x_3^2-\tfrac13\right)
                          +O(|x|^{-3-\eta}).                       \tag{4}
$$

## 两种角积分

在 $F(R)$ 的第二式中，整枚 $|x|\le R$ 球对和零，由立方对称立即成立。只留球外 $\{|x_3|\le R\}$。$|x|\asymp s\ge R$ 每一二幂层至多 $C R s^2$ 枚，(4) 的余项在该区之和 $O(R^{-\eta})$。把格和换成积分，在每层内部单位胞以 Lipschitz 上盖付 $O(Rs^{-2})$，靠平面或球面付 $O(s^{-1})$。轴向次数给 $d(R)$ 的同一替换也有幂余量。故以 $t=\log R$ 记，
$$
 \begin{aligned}
   d(R)&=3\int_0^\infty e^{-3v}a(t+v)\,dv+O(R^{-\epsilon}),\\
   F(R)&=\tfrac32\int_0^\infty (e^{-v}-e^{-3v})a(t+v)\,dv
                                                 +O(R^{-\epsilon}).
 \end{aligned}                                                       \tag{5}
$$
第二行只需用球面概率下 $\widehat x_3$ 在 $[-1,1]$ 均匀，限制 $|\widehat x_3|\le e^{-v}$ 后，$\widehat x_3^2-1/3$ 的未归一积分为 $(e^{-3v}-e^{-v})/3$。两指数核相卷即得 (2) 第一行。

对固定面 $x_3=n>0$，$|x|\asymp s\ge n$ 每档至多 $Cs^2$ 个点，先用 (4) 再作二维极坐标，面积元为 $2\pi r\,dr$。因此
$$
       n L(n)=\frac{9l_D}{8}\int_0^\infty
          \left(e^{-3v}-\tfrac13 e^{-v}\right)a(\log n+v)\,dv
                                      +O(n^{-\epsilon}).
$$
用 (5) 即得 (2) 第二行。

[unit]: ../../20261212-ising-trace-ward/unit.md
[flux]: ../../20261212-ising-trace-ward/flux.md
[rot]: ../../20261212-ising-trace-ward/rotate.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
