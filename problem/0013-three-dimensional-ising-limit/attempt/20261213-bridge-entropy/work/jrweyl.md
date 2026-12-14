# 任意光滑 Weyl 因子的曲率响应

## 1　实作用诱导的曲率项

承接[三球压差 (1)–(2)](jrradius.md)的 $X=X_v$、$Q$、$T_i=p_i v_i$、$\kappa_X$、$\delta>0$ 及全部候选前提，仍要求 $h<2$。以下为纸面候选。单位三球圆度规记作 $g_0$。取任意光滑实函数 $\sigma$，
$$
        g=e^{2\sigma}g_0,\qquad g_s=s^2g,\qquad
        f_i=(s e^\sigma)^{p_i}v_i .
$$
定义三球上扣掉平直体压的量
$$
       \mathscr W_X(g_s)=
           \int_{\mathbb S^3}P(f(z))\,dV_0
                              -\mathcal A_{\mathbb S^3_1}(f).
$$
这里直接由原来的平直或三球作用定义，未额外假设在弯曲空间上有实际格点标度极限。按[共形折叠 (1)–(2)](irfold.md)此量对换图不变。共振选择在两项间相消。常数 $\sigma=0$ 时是 $H(\delta_s v)$。

**结论。** 取标量曲率 $R_g$ 的符号为 $R_{g_0}=6$。则
$$
 \boxed{\begin{aligned}
  \mathscr W_X(g_s)
       &=s\frac{\kappa_X}{6V}\int R_g\,dV_g+O_{X,g}(s^{1-\delta}),\\
  \left.\partial_t\mathscr W_X(e^{2t\phi}g_s)\right|_{t=0}
       &=s\frac{\kappa_X}{6V}\int \phi R_g\,dV_g
                  +O_{X,g}\big(s^{1-\delta}\|\phi\|_{L^1(g)}\big) .
 \end{aligned}}                                                    \tag{1}
$$
对任意光滑 $\phi$，误差常数只须 $\sigma$ 在共同有界 $C^3$ 球。尤其本式不要求 $\sigma$ 的幅度小，也不要求 $R_g$ 有固定符号。系数为真实平直应力迹二点的二阶空间矩除以 $24$。等价写法是
$$
                  \int R_g\,dV_g
           =\int_{\mathbb S^3}\big(8|\nabla_0 e^{\sigma/2}|^2+
                                                6 e^\sigma\big)dV_0 .
$$
这是在整个圆度规共形类内的 Einstein–Hilbert 项和一次变分。没有对超出此共形类的度规作断言。

## 2　每点消去一阶梯度

$\mathscr W$ 的 Weyl 导数在固定 $s$ 由一个局部一次可积密度乘 $dV_{g_s}$ 表示。确实 $\log Z$ 的一阶核可积由[配对稿第 4 节](uvspherepair.md)给出，二次有限部在光滑表上求一次导数也由函数给出，沿 $\delta_{e^t}$ 的 $P$ 导数由体压伸缩律给出，不要求 $P$ 对横向耦合可微。

在每一点 $o$ 取局部 Möbius 坐标 $x$ 使
$$
            g_s=e^{2\ell(x)}\,dx^2,\qquad
              \ell(0)=0,\quad \nabla\ell(0)=0 .
$$
可先将 $o$ 放在立体投影中心，换长度后使倍率在中心为一，然后使用
$$
                 x\ \mapsto\
             \frac{x-a|x|^2}{1-2a\cdot x+|a|^2|x|^2}
$$
预合成。其零点微分是恒等，长度倍率的对数梯度为 $2a$，选 $a$ 抵消原一阶梯度。$|a|\le C_g/s$，故在 $|x|\le c_gs$ 内 $\|\partial^j\ell\|_\infty\le C_g s^{-j}$，$1\le j\le3$。中心有
$$
             \Delta\ell(0)=-R_g(o)/(4s^2),
$$
由 $R_{e^{2\ell}dx^2}=e^{-2\ell}(-4\Delta\ell-2|\nabla\ell|^2)$。

固定图求变分，中心处用光滑概率窗趋于点。体压的一阶导数为 $3P(v)-\mathcal C(v)$，换图异常在两项中抵消。真实作用的导数按[三球压差第 2–3 节](jrradius.md)原样计算，外域保持任意实作用；该证明只用局部 (5) 的二阶消失、内部真空与壁条件。现在 $B_L$ 中
$$
    a_i(x)=v_i(e^{p_i\ell(x)}-1)
      = T_i \ell(x)+O_{X,g}(|x|^4/s^4),\qquad L=s^\alpha .
$$
这恰满足[中心迹估计 (1)](jrmark.md)。窗下的真实作用导数密度在中心趋于
$$
        m\cdot T+\int_{B_L}\ell(x) C_X(|x|)\,dx+O_{X,g}(L^{-3})
$$
所给的区间，$m\cdot T=3P(v)-\mathcal C(v)$。这里在 Lebesgue 点取极限即可，点随图选取不会改变 Lebesgue 点性质。各分量图变换中的倍率在中心为一，若只使用沿 $T$ 的换基估计，其余趋零的窗系数由原图各分量的一阶密度在该点可取平均而消失。

把 $\ell$ 换成在零点的二次多项式，余项积分至多
$C_{X,g}s^{-3}(1+\log L)$，由 $C_X(r)\le Cr^{-6}$ 于大端。二次项延至全空间误差至多 $C_{X,g}/(s^2 L)$。两者均为 $O_{X,g}(L^{-3})$。由旋转不变性，主项为
$$
  \frac{\Delta\ell(0)}6\int |x|^2 C_X(|x|)\,dx
                    =-\frac{\kappa_X}{6V}\frac{R_g(o)}{s^2}.
$$
体压减实际导数，再乘 $dV_{g_s}=s^3dV_g$，得到 (1) 第二式。

## 3　恢复零阶值

沿 $g(t)=e^{2t\sigma}g_0$ 积分。由曲率变化公式和闭流形上 $\int\Delta_g\phi\,dV_g=0$，
$$
    \left.\partial_t\int R_{e^{2t\phi}g}\,dV_{e^{2t\phi}g}\right|_0
                            =\int \phi R_g\,dV_g .
$$
(1) 第二式的误差在这条路径一致。初值由[三球压差 (2)](jrradius.md)给出，证第一式。最后显式 Dirichlet 形式由曲率变化公式分部积分得到。

因此可以在整个上述共形类同时减掉已确定系数的局部曲率项。余量的一次变分有共同幂改进，尚不能据此对二次变分逐点求极限，也没有得到余量的单调性。
