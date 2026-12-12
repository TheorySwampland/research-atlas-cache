# 自由能换尺与二阶接触项

取[压力 (1)–(3)](pressure.md)的单位，$X^{[a]},c_X(a),L_X(a)$ 由[同一磁列 (5)](limit.md)给出。写
$$
 \begin{aligned}
        \kappa'=\kappa a^3/L_X(a),\qquad
        s'=s a^3/c_X(a),\qquad
        B_X(a)=\int_{1<|x|_\infty\le a}K_X(x)\,d^3x .
 \end{aligned}
$$
$a<1$ 时约定反向有号积分。无须 D。全相图上有
$$
             \boxed{\quad
          \Pi_{X^{[a]}}(\kappa',s')
            =a^3\left[\Pi_X(\kappa,s)-\tfrac12\kappa^2 B_X(a)\right] .
                     \quad}
 \tag{1}
$$
$B_X(ab)=B_X(a)+a^3 L_X(a)^{-2}B_{X^{[a]}}(b)$。这是按两热插入的真实去心核所定的有限变化，无须假设体方差属于哪一支。

确实，在格上 $\kappa',s'$ 分别用 $\lambda_{aR}/\lambda_R,u_{aR}/u_R$ 代替 $L_X(a),c_X(a)$ 即保持同一微观参数。于是每站压及所扣的一阶项在换算后只乘 $a^3$。二阶项的差除以 $\kappa^2a^3/2$ 正为
$$
       \frac{\lambda_R^2}{9R^3}\sum_{i,j=1}^3
         \sum_{R<|x|_\infty\le aR}
          E_0[\varepsilon_{(0,i)}\varepsilon_{(x,j)}] .
$$
按[分离插入 (4)](input.md)趋于 $B_X(a)$。局部一致性允许变参数，得 (1)。链式关系由核的换尺式立即得到。改成球形截止只须增加两种截止间的同类积分作二次常数。

## 在一条满足 D 的实际切线上

本节起另要求 $X^{[a]}=X$ 对全部 $a>0$。于是 $c_X(a)=a^{\Delta_\sigma}$，$L_X(a)=a^{\Delta_\epsilon}$，写
$$
    y_t=3-\Delta_\epsilon,\quad y_h=3-\Delta_\sigma,\quad
    p=3-2\Delta_\epsilon=2y_t-3,\qquad
    b=\int_{\partial[-1,1]^3}K_X(x)\,dS(x)>0 .
$$
由核的齐次性，$B_X(a)=b(a^p-1)/p$，$p=0$ 时取 $b\log a$。若同列还欧氏不变且 $p=0$，$b=4\pi K_X(e_1)$，由对数壳的球坐标积分得出，换同类截止其值不变。

$p\ne0$ 时取 $\widehat\Pi=\Pi_X+b\kappa^2/(2p)$，则
$$
      \boxed{\quad
         \widehat\Pi(a^{y_t}\kappa,a^{y_h}s)=a^3\widehat\Pi(\kappa,s).
                      \quad}
 \tag{2}
$$
因此 $\Pi_X(0,s)=C_h|s|^{3/y_h}$，$C_h>0$，且
$$
          \Pi_X(\kappa,0)
       = C_{\pm}|\kappa|^{3/y_t}-\frac b{2p}\kappa^2,\quad
                                      \pm\kappa>0 .
 \tag{3}
$$
两温度支的常数无须相同。$p=0$ 时临界等温式不变，而
$$
     \boxed{\qquad
           \Pi_X(\kappa,0)=
                  C_{\pm}\kappa^2-\frac{b}{2y_t}\kappa^2\log|\kappa| .
                  \qquad}
 \tag{4}
$$
这给出了共振时的对数系数，未另设比热幂律。具体由 (1) 取 $a=|\kappa|^{1/y_t}$ 施加到 $(\pm1,0)$。全图在可微处满足
$$
       (3-y_t\kappa\partial_\kappa-y_hs\partial_s)\Pi_X
                     =\tfrac12 b\kappa^2 .
 \tag{5}
$$
在降温零场的两种单侧读法下也相同。此式仅为齐次热力学恒等式，不给局部应力张量迹的结论。

## 解析的状态方程

对 $s>0$，
$$
      m_X(\kappa,s)=s^{\Delta_\sigma/y_h}
                   F(\kappa s^{-y_t/y_h}),\qquad F(u)=m_X(u,1).
 \tag{6}
$$
$F$ 在整条实轴实解析且为正，由[温度窗](massive.md)。这不需要挑选或扣除 $b$ 的值。$F$ 足以恢复两支的磁压。并且给定 $b$ 及热单位，连两支的**零场**常数也由 $F$ 约束。若 $p\ne0$，有
$$
 C_\pm
  =\lim_{v\to\infty}
       \left[\sum_{j=0}^{n}
              \frac{(\pm1)^j}{j!}
                 v^{(3-jy_t)/y_h}\partial_\kappa^j\widehat\Pi(0,1)
                                 -P_X(\pm1,v)\right],
       \qquad n=\lfloor3/y_t\rfloor .
 \tag{7}
$$
这里 $1<3/y_t<3$ 且非整数，各项中
$$
               \partial_\kappa^j\widehat\Pi(0,1)
                    =\frac{y_h F^{(j)}(0)}{3-j y_t}.
$$
由 (2) 在 $s=v$ 的热 Taylor 展开及磁导数即得。具体地，缩至 $s=1$ 后只须把 $\widehat\Pi(\pm v^{-y_t/y_h},1)$ 展至 $n$ 阶，余量乘回 $v^{3/y_h}$ 仍趋零。故无需在零场处求高阶压导数。

若 $p=0$，(1) 在 $s=v$ 多出 $-b\kappa^2\log v/(2y_h)$，二阶 Taylor 的未知常数在两支相减时消去，且
$$
 \begin{aligned}
        F''(0)&=-b/y_h,\\
        C_+-C_-&=\lim_{v\to\infty}
                \left[\frac{2y_h F'(0)}{3-y_t}v^{(3-y_t)/y_h}
                     -P_X(1,v)+P_X(-1,v)\right] .
 \end{aligned}                                                    \tag{8}
$$
这一分支加任意共同二次常数不改 (1)、(5)、(6)，故须保留截止约定才能指定个别 $C_\pm$。未假设某个允许的 $p$ 已由真实格点实现。
